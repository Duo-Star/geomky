from .common import spec

SPECS = [
    spec(
        "l_join_d_d",
        "两点连线",
        "两齐次点叉积得到过两点的直线。",
        r"""<p>两点 \(\mathbf p=(x_1:y_1:z_1)\)、\(\mathbf q=(x_2:y_2:z_2)\) 的连线为</p>
\[
\mathbf l=\mathbf p\times\mathbf q.
\]
<p>直线坐标 \((a:b:c)\) 表示 \(ax+by+cz=0\)，满足 \(\mathbf l^{\mathsf T}\mathbf p=\mathbf l^{\mathsf T}\mathbf q=0\)。两点重合时叉积为零直线。</p>""",
        [
            "A : d_xy_f_f -2 -1 # red",
            "B : d_xy_f_f 2 1 # sky",
            "l : l_join_d_d A B # navy",
        ],
        notes=["两点重合时输出零直线 (0:0:0)，不定义唯一几何直线，但可作为下游零对象。"],
        related=["d_meet_l_l"],
    ),
    spec(
        "l_par_d_l",
        "过点平行线",
        "过点 P 且平行于直线 l 的直线：连接 P 与 l 的无穷远点。",
        r"""<p>直线 \(l\) 的方向无穷远点为 \(P_\infty(l)=(b:-a:0)\)。过点 \(P\) 且与 \(l\) 平行的直线就是</p>
\[
m = P\times P_\infty(l).
\]
<p>两条直线平行等价于它们共享同一个方向无穷远点，因此“平行”不需要例外分支；对复系数直线同样按线性公式定义。</p>""",
        [
            "A : d_xy_f_f -2 0 # hidden",
            "B : d_xy_f_f 2 1 # hidden",
            "l : l_join_d_d A B # navy",
            "P : d_xy_f_f -0.5 1.5 # red",
            "m : l_par_d_l P l # sun",
        ],
        notes=[
            r"若 \(l\) 为无穷远直线，方向部分为零，<code>parallel_through</code> 返回零直线；P 恰在方向无穷远点时构造点重合，也返回零直线。",
            "调用形式为“点、直线”；等价变体 <code>l_par_l_d</code> 为“直线、点”。",
        ],
        related=["l_perp_d_l", "d_inf_l"],
    ),
    spec(
        "l_perp_d_l",
        "过点垂线",
        "过点 P 且垂直于直线 l 的直线：连接 P 与 l 的法向无穷远点 (a:b:0)。",
        r"""<p>欧氏正交由虚圆点定义的绝对度量给出：直线 \(l=(a:b:c)\) 的法向为 \((a,b)\)，其在无穷远处的点为 \((a:b:0)\)。过 \(P\) 的垂线为</p>
\[
m=P\times(a:b:0).
\]
<p>两条直线垂直的判据是方向部分正交 \(aa'+bb'=0\)，等价于无穷远点与 \(I,J\) 构成调和四点。</p>""",
        [
            "A : d_xy_f_f -2 0 # hidden",
            "B : d_xy_f_f 2 0 # hidden",
            "l : l_join_d_d A B # navy",
            "P : d_xy_f_f 0.5 1.5 # red",
            "m : l_perp_d_l P l # sun",
        ],
        notes=[
            r"对无穷远直线（\(a=b=0\)）返回零直线；对复系数直线同样按线性公式定义“垂直”。",
            "调用形式为“点、直线”；等价变体 <code>l_perp_l_d</code> 为“直线、点”。",
        ],
        related=["l_par_d_l", "circular-points"],
    ),
    spec(
        "l_polar_d_c",
        "点的极线",
        "点关于圆锥曲线的极线 l = Q p。",
        r"""<p>对圆锥曲线 \(Q\) 及点 \(\mathbf p\)，极线为</p>
\[
\mathbf l=Q\mathbf p
\]
<p>（对称矩阵使极线协变向量可直接用矩阵乘点得到）。当 \(\mathbf p\) 在曲线上时，极线就是该点处的切线；点在曲线外时得到两条切线的切点弦；点在曲线内时得到外部一条实/复极线。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "P : d_xy_f_f 0 1.5 # red",
            "l : l_polar_d_c P C # sun",
        ],
        notes=[
            "极线与点的代表元缩放无关；零曲线时极线为零直线。",
            "点在虚圆点上或极线退化时仍是合法直线/零对象，不做特殊失败。",
        ],
        related=["d_polar_l_c", "conic-sections", "x_tangent_d_c"],
    ),
    spec(
        "l_line_dd",
        "骈点连线",
        "骈点两个分点的连线，是无序点对的载线。",
        r"""<p>对骈点 \(D=\{P,Q\}\)，其自连线为</p>
\[
l_D=P\times Q.
\]
<p>骈点无序，交换 \(P,Q\) 只改变叉积符号，不改变射影直线。若两分点重合，连线为零直线。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # red",
            "B : d_xy_f_f 1.5 0.5 # sky",
            "DD : dd_pair_d_d A B # hidden",
            "l : l_line_dd DD # sun",
        ],
        notes=["两分点重合或为零对象时输出零直线。"],
        related=["du-dot", "dd_pair_d_d"],
    ),
    spec(
        "l_radaxis_c_c",
        "两圆根轴",
        "两圆等幂点轨迹：从圆方程消去二次项得到的一次直线。",
        r"""<p>把两圆写成广义圆形式 \(Q_i=A_i(x^2+y^2)+2D_ixz+2E_iyz+F_iz^2\)。两圆等幂条件 \(Q_1/A_1=Q_2/A_2\) 相减消去 \(x^2+y^2\)，得到根轴</p>
\[
(2(A_2D_1-A_1D_2))x+2(A_2E_1-A_1E_2)y+(A_2F_1-A_1F_2)z=0.
\]
<p>同心相异两圆给出无穷远直线；重合两圆给出零直线；其中一个成员是广义直线 \(z(ax+by+cz)=0\) 时，根轴自动退化为该直线。</p>""",
        [
            "O1 : d_xy_f_f -0.8 0 # hidden",
            "O2 : d_xy_f_f 0.8 0 # hidden",
            "C1 : c_circle_cr_d_f O1 1.5 # navy",
            "C2 : c_circle_cr_d_f O2 1.5 # forest",
            "l : l_radaxis_c_c C1 C2 # sun",
        ],
        notes=[
            "公式按圆的系数形式推导，接口不检查成员为圆；任意圆锥曲线的结果只是代数延拓。",
            "两圆相离、相交或内含都得到同一条垂直连心线的根轴；同心时得到无穷远直线。",
        ],
        related=["d_radcenter_c_c_c", "tri-circle", "c_circle_cr_d_f"],
    ),
    spec(
        "l_asline_c",
        "退化曲线提取直线",
        "从秩 1 二重直线圆锥曲线 Q = l lᵀ 中提取直线 l。",
        r"""<p>二重直线圆锥曲线的矩阵为秩 1 对称矩阵</p>
\[
Q=\mathbf l\,\mathbf l^{\mathsf T},\qquad \mathbf l(\mathbf x)=0,
\]
<p>其方程等价于 \(l(x)^2=0\)。实现直接取矩阵模长最大的一行并归一化，恢复直线 \(l\)（与整体符号无关）。</p>""",
        [
            "A : d_xy_f_f -2 -1 # hidden",
            "B : d_xy_f_f 2 1 # hidden",
            "l : l_join_d_d A B # navy",
            "C : c_asconic_l l # hidden",
            "m : l_asline_c C # sun",
        ],
        notes=[
            "数学前提是矩阵秩为 1；接口不校验，对秩 2/3 矩阵只按最大行系数返回，并不代表退化直线。",
            r"注意 <code>c_asconic_l</code> 构造的是 \(l^2\) 二次型，而不是广义圆空间中的 \(l\cup l_\infty\)。",
        ],
        related=["c_asconic_l", "d_asdot_c", "x_asxline_c"],
    ),
    spec(
        "l_conj_l",
        "直线复共轭",
        "逐分量取复共轭，实直线固定、复直线变为共轭直线。",
        r"""<p>直线的共轭按系数逐分量进行：</p>
\[
\overline{\mathbf l}=(\bar a:\bar b:\bar c).
\]
<p>它把点在 \(l\) 上等价地映射到共轭点在共轭直线上；实直线（允许整体复相位）是共轭不动点。双曲线渐近线、虚焦点对应极线等共轭成对出现。</p>""",
        [
            "A : d_xy_f_f -1 1 # red",
            "B : d_xy_f_f 1.5 0.5 # sky",
            "l : l_join_d_d A B # navy",
            "m : l_conj_l l # sun",
        ],
        notes=["实直线作为射影直线固定；演示中两直线重合，用于说明实几何在共轭下不变。"],
        related=["d_conj_d", "c_conj_c"],
    ),
    spec(
        "l_symm_l_d",
        "直线关于点对称",
        "直线在中心对称下的像：用伴随矩阵变换协变直线坐标。",
        r"""<p>中心对称矩阵 \(H_C\) 把点变为 \(\mathbf p'=H_C\mathbf p\)。直线是协变向量，按逆置变换</p>
\[
\mathbf l' = H_C^{-\mathsf T}\mathbf l \propto \operatorname{adj}(H_C)^{\mathsf T}\mathbf l .
\]
<p>用伴随矩阵替代真逆，使中心在无穷远或退化时自动传播为零/退化直线。</p>""",
        [
            "A : d_xy_f_f -1.5 -1 # hidden",
            "B : d_xy_f_f 1.5 0.5 # hidden",
            "l : l_join_d_d A B # navy",
            "O : d_xy_f_f 0.5 0 # red",
            "m : l_symm_l_d l O # sun",
        ],
        notes=["中心在无穷远时伴随矩阵退化，结果可能为零直线。"],
        related=["l_symm_l_l", "d_symm_d_d", "c_symm_c_d"],
    ),
    spec(
        "l_symm_l_l",
        "直线关于直线对称",
        "直线关于另一条轴的镜像反射。",
        r"""<p>轴直线 \(s=(a:b:c)\) 的反射矩阵为 \(H_s\)（见点关于直线对称）。协变直线按</p>
\[
\mathbf l' \propto \operatorname{adj}(H_s)^{\mathsf T}\mathbf l
\]
<p>变换，等价于「\(l\) 与 \(l'\) 关于轴 \(s\) 镜像」。若 \(l\) 与 \(s\) 重合则输出自身；若 \(l\) 平行于 \(s\)，像仍平行于 \(s\)。</p>""",
        [
            "A : d_xy_f_f -1 1 # hidden",
            "B : d_xy_f_f 2 1.5 # hidden",
            "l : l_join_d_d A B # navy",
            "S1 : d_xy_f_f -2 0 # hidden",
            "S2 : d_xy_f_f 2 0 # hidden",
            "s : l_join_d_d S1 S2 # sky dashed",
            "m : l_symm_l_l l s # sun",
        ],
        notes=["轴为无穷远直线或零直线时矩阵退化，结果为非有限/零对象。"],
        related=["l_symm_l_d", "d_symm_d_l", "c_symm_c_l"],
    ),
    spec(
        "l_conjdiam_c_l",
        "共轭直径",
        "方向平行于 l 的共轭直径：l 的无穷远点关于曲线的极线。",
        r"""<p>只由直线方向决定：取 \(l\) 的方向无穷远点 \(D_\infty=(b:-a:0)\)，关于曲线作极线：</p>
\[
l^* = Q\,D_\infty.
\]
<p>几何上若 \(l\) 是中心二次曲线的一条直径方向，则 \(l^*\) 是平分所有平行于 \(l\) 的弦的共轭直径；对椭圆/双曲线这是过中心的直线，对抛物线给出轴方向相关的无穷远/退化结果。平行于 \(l\) 的任意直线得到同一条共轭直径。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "D : d_xy_f_f 2 0 # red",
            "l : l_join_d_d O D # forest",
            "m : l_conjdiam_c_l C l # sun",
        ],
        notes=[
            "结果只依赖 l 的方向：平移 l 不改变输出。",
            "等价变体 <code>l_conjdiam_l_c</code> 实参顺序为“直线、圆锥曲线”。",
        ],
        related=["conic-sections", "l_polar_d_c"],
    ),
    spec(
        "l_deriv_qd",
        "合点衍线",
        "合点的两个衍骈分点连线，依赖合点配对约定。",
        r"""<p>对合点 \(Q=\{\{p,q\},\{m,n\}\}\)，两个衍点为</p>
\[
X_1=(p\times n)\cap(m\times q),\qquad
X_2=(p\times m)\cap(n\times q),
\]
<p>衍线就是 \(X_1X_2\)。它也可看作完全四点形由该配对确定的第三条对角线的极线/调和共轭结构。配对改变时衍线会改变。</p>""",
        [
            "L1 : d_xy_f_f 0 -2 # hidden",
            "L2 : d_xy_f_f 0 2 # hidden",
            "ym : l_join_d_d L1 L2 # hidden",
            "L3 : d_xy_f_f -2 0 # hidden",
            "L4 : d_xy_f_f 2 0 # hidden",
            "xm : l_join_d_d L3 L4 # hidden",
            "xa : x_pair_l_l ym xm # hidden",
            "M1 : d_xy_f_f 0 1 # hidden",
            "M2 : d_xy_f_f 1 0 # hidden",
            "la : l_join_d_d M1 M2 # hidden",
            "M3 : d_xy_f_f 1 -1 # hidden",
            "M4 : d_xy_f_f 3 1 # hidden",
            "lb : l_join_d_d M3 M4 # hidden",
            "xb : x_pair_l_l la lb # hidden",
            "Q : qd_ins_x_x xa xb # red",
            "l : l_deriv_qd Q # sun",
        ],
        notes=[
            "衍线依赖合点配对：<code>qd_ins_x_x</code> 使用交错配对；<code>qd_d4</code> 使用输入顺序配对。",
            "配对不同可能得到不同的对角点连线；交换两骈点或骈点内部次序不改变几何结果。",
        ],
        related=["qu-dot", "dd_deriv_qd", "d_center_qd"],
    ),
    spec(
        "l_l_l_tl",
        "汆线三边解构",
        "按存储顺序拆出汆线的三条直线。",
        r"""<p>汆线是三条直线的无序三元组，但内部按构造输入保存顺序。本方法返回 \((l,m,n)\)，三个输出名与存储顺序一一对应。</p>""",
        [
            "A : d_xy_f_f 0 0 # hidden",
            "B : d_xy_f_f 2 0 # hidden",
            "C : d_xy_f_f 0.5 1.5 # hidden",
            "l1 : l_join_d_d A B # hidden",
            "l2 : l_join_d_d B C # hidden",
            "l3 : l_join_d_d C A # hidden",
            "TL : tl_l_l_l l1 l2 l3 # hidden",
            "m1 m2 m3 : l_l_l_tl TL # sun",
        ],
        notes=[
            "输出顺序等于构造实参顺序；几何对象本身对三条线的排列不敏感。",
            "需要顶点请用 <code>td_vertices_tl</code>。",
        ],
        related=["tri-line", "tl_l_l_l", "td_vertices_tl"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "l_euler_td",
        "汆点欧拉线",
        "三角形外心与垂心的连线，非退化时也过重心与九点圆心。",
        r"""<p>对三角形 \(T=\{P,Q,R\}\)，欧拉线为</p>
\[
e=O\cup H,
\]
<p>其中 \(O\) 为外心，\(H\) 为垂心。非退化实三角形中重心 \(G\) 与九点圆心 \(N\) 也位于 \(e\) 上，并满足 \(O,G,H\) 成比例分割。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "O : d_circumcenter_td T # navy",
            "H : d_orthocenter_td T # ube",
            "e : l_euler_td T # sun",
        ],
        notes=[
            "等边三角形或某些退化情形中外心与垂心重合，连线叉积为零直线（欧拉线不唯一/未定义）。",
            "三点共线时外心与垂心都在法向无穷远方向，也可能退化为零直线或无穷远直线。",
        ],
        related=["tri-dot", "d_circumcenter_td", "d_orthocenter_td", "d_ninecenter_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "l_l_dissoc_x",
        "叉线解构",
        "按存储顺序把叉线拆成两条直线。",
        r"""<p>叉线 \(X=\{l,m\}\) 几何上无序，解构返回存储顺序下的两个成员直线 \((l,m)\)。输出顺序来自构造/分解过程，交换成员不改变叉线本身。</p>""",
        [
            "A : d_xy_f_f -2 -1 # hidden",
            "B : d_xy_f_f 2 1 # hidden",
            "C : d_xy_f_f -2 1 # hidden",
            "D : d_xy_f_f 2 -1 # hidden",
            "l : l_join_d_d A B # hidden",
            "m : l_join_d_d C D # hidden",
            "X : x_pair_l_l l m # hidden",
            "l1 l2 : l_l_dissoc_x X # sun",
        ],
        notes=["若需要无序整体请保留叉线；拆开后不要依赖 l1/l2 与某个几何分支的固定对应。"],
        related=["cross-line", "x_pair_l_l", "c_asconic_x"],
    ),
]
