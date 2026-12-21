import pathlib
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

def _q4_ke(nu: float = 0.3) -> np.ndarray:
    k = np.array([
        0.5 - nu / 6.0, 0.125 + nu / 8.0, -0.25 - nu / 12.0, -0.125 + 3.0 * nu / 8.0,
        -0.25 + nu / 12.0, -0.125 - nu / 8.0, nu / 6.0, 0.125 - 3.0 * nu / 8.0,
    ], dtype=np.float64)
    idx = np.array([
        [0, 1, 2, 3, 4, 5, 6, 7],
        [1, 0, 7, 6, 5, 4, 3, 2],
        [2, 7, 0, 5, 6, 3, 4, 1],
        [3, 6, 5, 0, 7, 2, 1, 4],
        [4, 5, 6, 7, 0, 1, 2, 3],
        [5, 4, 3, 2, 1, 0, 7, 6],
        [6, 3, 4, 1, 2, 7, 0, 5],
        [7, 2, 1, 4, 3, 6, 5, 0],
    ], dtype=np.int64)
    return (1.0 / (1.0 - nu * nu)) * k[idx]

def solve_simp_cantilever(nelx: int = 48, nely: int = 24, volfrac: float = 0.40, penal: float = 3.0, rmin: float = 1.5, n_iter: int = 28) -> np.ndarray:
    emin, e0 = 1e-6, 1.0
    ke = _q4_ke(0.3)
    ndof = 2 * (nelx + 1) * (nely + 1)
    edof = np.zeros((nelx * nely, 8), dtype=np.int64)
    for elx in range(nelx):
        for ely in range(nely):
            el = ely + elx * nely
            n1 = (nely + 1) * elx + ely
            n2 = (nely + 1) * (elx + 1) + ely
            edof[el] = [2 * n1 + 2, 2 * n1 + 3, 2 * n2 + 2, 2 * n2 + 3, 2 * n2, 2 * n2 + 1, 2 * n1, 2 * n1 + 1]
    i_k = np.kron(edof, np.ones((8, 1), dtype=np.int64)).ravel()
    j_k = np.kron(edof, np.ones((1, 8), dtype=np.int64)).ravel()
    f_rows, f_cols, f_vals = [], [], []
    rad = int(np.ceil(rmin))
    for i1 in range(nelx):
        for j1 in range(nely):
            e1 = i1 * nely + j1
            for i2 in range(max(i1 - rad + 1, 0), min(i1 + rad, nelx)):
                for j2 in range(max(j1 - rad + 1, 0), min(j1 + rad, nely)):
                    fac = rmin - np.hypot(i1 - i2, j1 - j2)
                    if fac > 0.0:
                        f_rows.append(e1)
                        f_cols.append(i2 * nely + j2)
                        f_vals.append(fac)
    h_mat = sp.csc_matrix((f_vals, (f_rows, f_cols)), shape=(nelx * nely, nelx * nely))
    h_sum = np.asarray(h_mat.sum(axis=1)).ravel()
    fixed = np.arange(0, 2 * (nely + 1), dtype=np.int64)
    free = np.setdiff1d(np.arange(ndof, dtype=np.int64), fixed)
    rhs = np.zeros(ndof, dtype=np.float64)
    tip_node = (nely + 1) * nelx + (nely // 2)
    rhs[2 * tip_node + 1] = -1.0
    x = np.full(nelx * nely, volfrac, dtype=np.float64)
    u = np.zeros(ndof, dtype=np.float64)
    for _ in range(n_iter):
        s_k = ((ke.ravel()[:, None]) * (emin + (x ** penal) * (e0 - emin))[None, :]).T.ravel()
        k_glob = sp.csc_matrix((s_k, (i_k, j_k)), shape=(ndof, ndof))
        u[free] = spla.spsolve(k_glob[free, :][:, free], rhs[free])
        ce = (u[edof] @ ke * u[edof]).sum(axis=1)
        dc = -penal * (e0 - emin) * (x ** (penal - 1.0)) * ce
        dc = np.asarray(h_mat @ (x * dc)).ravel() / np.maximum(1e-6, x * h_sum)
        l1, l2, move = 0.0, 1e6, 0.2
        while (l2 - l1) / (l1 + l2 + 1e-12) > 1e-3:
            lmid = 0.5 * (l2 + l1)
            xnew = np.clip(x * np.sqrt(np.maximum(0.0, -dc / max(lmid, 1e-12))), np.maximum(0.0, x - move), np.minimum(1.0, x + move))
            if xnew.mean() > volfrac:
                l1 = lmid
            else:
                l2 = lmid
        x = xnew
    return x.reshape((nelx, nely)).T

def extrude_smooth_bracket(dens: np.ndarray, scale: int = 3, sigma: float = 1.4, level: float = 0.45, max_thick: float = 9.0):
    from scipy.ndimage import distance_transform_edt, gaussian_filter, zoom
    import trimesh
    hi = gaussian_filter(zoom(dens.astype(np.float64), scale, order=1), sigma=sigma)
    solid = hi >= level
    edt = distance_transform_edt(solid).astype(np.float64)
    edt = edt / max(float(edt.max()), 1.0)
    h, w = solid.shape
    step = 2.0 / float(scale)
    boxes = []
    for gy in range(h):
        for gx in range(w):
            if solid[gy, gx]:
                d = max(1.2, max_thick * (0.35 + 0.65 * float(edt[gy, gx])))
                b = trimesh.creation.box(extents=(step * 1.04, step * 1.04, d))
                b.apply_translation((gx * step, (h - gy) * step, 0.0))
                boxes.append(b)
    mesh = trimesh.util.concatenate(boxes)
    mesh.merge_vertices()
    trimesh.smoothing.filter_taubin(mesh, lamb=0.5, nu=-0.53, iterations=10)
    return solid, mesh

def solve_simp_multiload(
    nelx: int = 48,
    nely: int = 24,
    volfrac: float = 0.40,
    penal: float = 3.0,
    rmin: float = 1.5,
    n_iter: int = 28,
    loads: tuple[tuple[int, float, float], ...] | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    emin, e0 = 1e-6, 1.0
    ke = _q4_ke(0.3)
    ndof = 2 * (nelx + 1) * (nely + 1)
    edof = np.zeros((nelx * nely, 8), dtype=np.int64)
    for elx in range(nelx):
        for ely in range(nely):
            el = ely + elx * nely
            n1 = (nely + 1) * elx + ely
            n2 = (nely + 1) * (elx + 1) + ely
            edof[el] = [2 * n1 + 2, 2 * n1 + 3, 2 * n2 + 2, 2 * n2 + 3, 2 * n2, 2 * n2 + 1, 2 * n1, 2 * n1 + 1]
    i_k = np.kron(edof, np.ones((8, 1), dtype=np.int64)).ravel()
    j_k = np.kron(edof, np.ones((1, 8), dtype=np.int64)).ravel()
    f_rows, f_cols, f_vals = [], [], []
    rad = int(np.ceil(rmin))
    for i1 in range(nelx):
        for j1 in range(nely):
            e1 = i1 * nely + j1
            for i2 in range(max(i1 - rad + 1, 0), min(i1 + rad, nelx)):
                for j2 in range(max(j1 - rad + 1, 0), min(j1 + rad, nely)):
                    fac = rmin - np.hypot(i1 - i2, j1 - j2)
                    if fac > 0.0:
                        f_rows.append(e1)
                        f_cols.append(i2 * nely + j2)
                        f_vals.append(fac)
    h_mat = sp.csc_matrix((f_vals, (f_rows, f_cols)), shape=(nelx * nely, nelx * nely))
    h_sum = np.asarray(h_mat.sum(axis=1)).ravel()
    fixed = np.arange(0, 2 * (nely + 1), dtype=np.int64)
    free = np.setdiff1d(np.arange(ndof, dtype=np.int64), fixed)
    tip_mid = (nely + 1) * nelx + (nely // 2)
    tip_top = (nely + 1) * nelx
    cases = loads if loads is not None else ((tip_mid, 0.0, -1.0), (tip_top, 0.5, -0.35))
    rhs_list = []
    for node_id, fx, fy in cases:
        r = np.zeros(ndof, dtype=np.float64)
        r[2 * node_id] = float(fx)
        r[2 * node_id + 1] = float(fy)
        rhs_list.append(r)
    x = np.full(nelx * nely, volfrac, dtype=np.float64)
    ce_total = np.zeros(nelx * nely, dtype=np.float64)
    for _ in range(n_iter):
        stiff = emin + (x ** penal) * (e0 - emin)
        s_k = ((ke.ravel()[:, None]) * stiff[None, :]).T.ravel()
        k_ff = sp.csc_matrix((s_k, (i_k, j_k)), shape=(ndof, ndof))[free, :][:, free]
        lu = spla.splu(k_ff)
        ce_unit = np.zeros(nelx * nely, dtype=np.float64)
        for r in rhs_list:
            u = np.zeros(ndof, dtype=np.float64)
            u[free] = lu.solve(r[free])
            ce_unit += (u[edof] @ ke * u[edof]).sum(axis=1)
        ce_total = stiff * ce_unit
        dc = -penal * (e0 - emin) * (x ** (penal - 1.0)) * ce_unit
        dc = np.asarray(h_mat @ (x * dc)).ravel() / np.maximum(1e-6, x * h_sum)
        l1, l2, move = 0.0, 1e6, 0.2
        while (l2 - l1) / (l1 + l2 + 1e-12) > 1e-3:
            lmid = 0.5 * (l2 + l1)
            xnew = np.clip(x * np.sqrt(np.maximum(0.0, -dc / max(lmid, 1e-12))), np.maximum(0.0, x - move), np.minimum(1.0, x + move))
            if xnew.mean() > volfrac:
                l1 = lmid
            else:
                l2 = lmid
        x = xnew
    return x.reshape((nelx, nely)).T, ce_total.reshape((nelx, nely)).T

def find_low_moment_splice(strain_energy: np.ndarray, margin_frac: float = 0.20) -> dict:
    se = np.asarray(strain_energy, dtype=np.float64)
    nelx = se.shape[1]
    lo = max(1, int(round(nelx * margin_frac)))
    hi = min(nelx - 1, int(round(nelx * (1.0 - margin_frac))))
    col_energy = se.sum(axis=0)
    window = col_energy[lo:hi]
    best_col = int(lo + np.argmin(window))
    return {
        'split_col': best_col,
        'split_frac': round(best_col / float(nelx), 4),
        'col_energy': round(float(col_energy[best_col]), 4),
        'peak_col_energy': round(float(col_energy[lo:hi].max()), 4),
    }

def _extrude_mask_slice(sub_solid: np.ndarray, x_offset_mm: float, scale: int = 2, max_thick: float = 9.0):
    from scipy.ndimage import distance_transform_edt
    import trimesh
    edt = distance_transform_edt(sub_solid).astype(np.float64)
    edt = edt / max(float(edt.max()), 1.0)
    h, w = sub_solid.shape
    step = 2.0 / float(scale)
    boxes = []
    for gy in range(h):
        for gx in range(w):
            if sub_solid[gy, gx]:
                d = max(1.2, max_thick * (0.35 + 0.65 * float(edt[gy, gx])))
                b = trimesh.creation.box(extents=(step * 1.04, step * 1.04, d))
                b.apply_translation((x_offset_mm + gx * step, (h - gy) * step, 0.0))
                boxes.append(b)
    mesh = trimesh.util.concatenate(boxes)
    mesh.merge_vertices()
    trimesh.smoothing.filter_taubin(mesh, lamb=0.5, nu=-0.53, iterations=10)
    return mesh

def split_and_export_dxf(solid: np.ndarray, mesh, split_col: int, out_dir: pathlib.Path, scale: int = 2) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    step = 2.0 / float(scale)
    cut_px = max(1, min(solid.shape[1] - 1, int(split_col * scale)))
    split_x = float(cut_px) * step
    left_m = _extrude_mask_slice(solid[:, :cut_px], 0.0, scale=scale)
    right_m = _extrude_mask_slice(solid[:, cut_px:], split_x, scale=scale)
    left_m.export(out_dir / 'bracket_left.glb')
    right_m.export(out_dir / 'bracket_right.glb')
    h, w = solid.shape
    segs = []
    for gy in range(h):
        for gx in range(w):
            if not solid[gy, gx]:
                continue
            x0, x1 = gx * step, (gx + 1) * step
            y0, y1 = (h - gy - 1) * step, (h - gy) * step
            if gy == 0 or not solid[gy - 1, gx]:
                segs.append(((x0, y1), (x1, y1)))
            if gy == h - 1 or not solid[gy + 1, gx]:
                segs.append(((x0, y0), (x1, y0)))
            if gx == 0 or not solid[gy, gx - 1]:
                segs.append(((x0, y0), (x0, y1)))
            if gx == w - 1 or not solid[gy, gx + 1]:
                segs.append(((x1, y0), (x1, y1)))
    dxf = ['0', 'SECTION', '2', 'ENTITIES']
    for (ax, ay), (bx, by) in segs:
        dxf.extend(['0', 'LINE', '8', 'OUTER_CONTOUR', '10', f'{ax:.3f}', '20', f'{ay:.3f}', '11', f'{bx:.3f}', '21', f'{by:.3f}'])
    dxf.extend(['0', 'ENDSEC', '0', 'EOF'])
    (out_dir / 'bracket_contour.dxf').write_text('\n'.join(dxf) + '\n', encoding='ascii')
    return {'split_x_mm': round(split_x, 3), 'left_tris': int(len(left_m.faces)), 'right_tris': int(len(right_m.faces)), 'dxf_lines': len(segs)}
