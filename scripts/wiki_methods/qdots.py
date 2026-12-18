from .common import spec


def qbase():
    return [
        "L1 : d_xy_f_f 0 -2 # hidden",
        "L2 : d_xy_f_f 0 2 # hidden",
        "ym : l_join_d_d L1 L2 # hidden",
        "L3 : d_xy_f_f -2 0 # hidden",
        "L4 : d_xy_f_f 2 0 # hidden",
        "xm : l_join_d_d L3 L4 # hidden",
        "M1 : d_xy_f_f 0 1 # hidden",
        "M2 : d_xy_f_f 1 0 # hidden",
        "la : l_join_d_d M1 M2 # hidden",
        "M3 : d_xy_f_f 1 -1 # hidden",
        "M4 : d_xy_f_f 3 1 # hidden",
        "lb : l_join_d_d M3 M4 # hidden",
    ]


SPECS = [
    spec(
        "qd_d4_d_d_d_d",
        "合点·四点",
        "按输入顺序把四点配成两个骈点，组成合点。",
        r"""<p>给定四点 \(A,B,C,D\)，构造合点</p>
\[
Q=\bigl\{\{A,B\},\ \{C,D\}\bigr\}.
\]
<p>合点在几何上是“两个骈点的无序对”，但四点完全四点形有 3 种分组方式；本方法采用输入顺序指定的分组 \(\{A,B\}\mid\{C,D\}\)。后续心点、衍点、衍线和骈叉线都依赖这一配对约定。</p>""",
        [
            "A : d_xy_f_f -2 -1 # red",
            "B : d_xy_f_f 2 1 # red",
            "C1 : d_xy_f_f -2 1 # sky",
            "D : d_xy_f_f 2 -1 # sky",
            "Q : qd_d4_d_d_d_d A B C1 D # sun",
        ],
        notes=[
            "Qdot 的绘制展开为四个点；若任一分点为零/复点，整个合点可能不绘制。",
            "换分组（如 A,C | B,D）会改变心点/衍点等导出量；不同配对的导出结构在射影意义下同构。",
        ],
        related=["qu-dot", "qd_dd2_dd_dd", "qd_ins_x_x"],
    ),
    spec(
        "qd_foci_c",
        "合点·虚实焦点",
        "把曲线的实焦点对与虚焦点对合在一起，形成四焦点合点。",
        r"""<p>对圆锥曲线 \(Q\)，求解对偶焦点铅笔得到两对焦点 \(D_1=\{F_1,F_2\}\)（主/实对）与 \(D_2=\{G_1,G_2\}\)（副/虚对），返回合点</p>
\[
Q_{\text{foci}}=\{D_1,D_2\}.
\]
<p>对椭圆/双曲线，\(D_1\) 是实焦点，\(D_2\) 是虚圆点相关的共轭虚焦点；对抛物线 \(D_1=\{F,P_\infty\}\)、\(D_2=\{I,J\}\)；圆的两对都缩并到圆心。</p>""",
        [
            "F1 : d_xy_f_f -1.5 0 # hidden",
            "F2 : d_xy_f_f 1.5 0 # hidden",
            "P : d_xy_f_f 0 2 # sky",
            "C : c_ellip_f2p_d_d_d F1 F2 P # navy",
            "Q : qd_foci_c C # red",
            "RF : dd_pair1_qd Q # sun",
        ],
        notes=[
            "椭圆/双曲线的合点含两个虚焦点，不是全实对象，因此整个合点默认不绘制；图中用 <code>dd_pair1_qd</code> 提取实焦点对显示。",
            "实焦点/虚焦点对的排序由代码按实性选择；虚焦点的具体代表元可能随共轭/相位选择变化，但骈点几何意义稳定。",
        ],
        related=["qu-dot", "dd_rfoci_c", "dx_directrix_c", "conic-sections"],
    ),
    spec(
        "qd_vertices_c",
        "合点·曲线顶点",
        "两条主轴分别与圆锥曲线相交得到的两对交点，共四个顶点组成合点。",
        r"""<p>设主轴对为 \(X_{\text{axes}}=\{a_1,a_2\}\)。顶点合点为每条主轴与曲线的交点骈点之并：</p>
\[
Q_{\text{vert}}=\{\,a_1\cap Q,\ a_2\cap Q\,\}.
\]
<p>椭圆给出四个实顶点；双曲线给出两个实顶点与两个共轭虚顶点；抛物线给出 \(\{\text{顶点},P_\infty\}\) 与 \(\{I,J\}\)；圆因主轴坐标约定给出两条直径端点。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # red",
            "V : d_xy_f_f 0 1.5 # sky",
            "C : c_conic_cde_d_d_d O U V # navy",
            "Q : qd_vertices_c C # sun",
        ],
        notes=[
            "椭圆的四个顶点全实，合点会绘制为四个点；双曲线/抛物线含虚点，合点默认不绘制（可用 <code>dd_pair1_qd</code> 提取主轴对）。",
            "顶点定义依赖主轴对约定；圆的主轴固定为过圆心的坐标轴方向。",
        ],
        related=["qu-dot", "conic-sections", "x_axes_c", "x_tangent_d_c"],
    ),
    spec(
        "qd_dd2_dd_dd",
        "合点·两骈点",
        "把两个骈点直接组成合点（配对由两个输入骈点给定）。",
        r"""<p>给定骈点 \(D_1=\{p,q\}\)、\(D_2=\{m,n\}\)，构造</p>
\[
Q=\{D_1,D_2\}=\bigl\{\{p,q\},\{m,n\}\bigr\}.
\]
<p>两个骈点整体无序，交换 \(D_1,D_2\) 不改变几何合点；每个骈点内部也无序。但四个单点如何分成两对由输入骈点决定。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # red",
            "B : d_xy_f_f 1.5 0.5 # red",
            "C1 : d_xy_f_f -1 1.5 # sky",
            "D : d_xy_f_f 1.5 -1 # sky",
            "DD1 : dd_pair_d_d A B # hidden",
            "DD2 : dd_pair_d_d C1 D # hidden",
            "Q : qd_dd2_dd_dd DD1 DD2 # sun",
        ],
        notes=[
            "存储仍保留第一/第二骈点槽位；<code>dd_pair1_qd</code>/<code>dd_pair2_qd</code> 读取槽位，但几何合点只把它们当无序二元组。",
            "交换两骈点或骈点内两点不改变心点/衍点等几何导出量（最多只是无序匹配）。",
        ],
        related=["qu-dot", "du-dot", "qd_d4_d_d_d_d", "qd_ins_x_x"],
    ),
    spec(
        "qd_ins_x_x",
        "合点·两叉线交点",
        "两条叉线的四个两两交点，按交错方式配成两个骈点。",
        r"""<p>设两条叉线 \(X_a=\{m,n\}\)、\(X_b=\{a,b\}\)，四个交点为</p>
\[
p_1=n\cap b,\quad p_2=n\cap a,\quad p_3=m\cap a,\quad p_4=m\cap b.
\]
<p>取交错配对</p>
\[
Q=\bigl\{\{p_1,p_3\},\ \{p_2,p_4\}\bigr\}.
\]
<p>这种配对在交换 \(X_a\) 两成员、交换 \(X_b\) 两成员下保持不变（最多交换两骈点），因此是两条叉线确定的规范配对；每个骈点各含每条叉线一支上的一个点。</p>""",
        qbase()
        + [
            "xa : x_pair_l_l ym xm # navy dashed",
            "xb : x_pair_l_l la lb # forest dashed",
            "Q : qd_ins_x_x xa xb # sun",
        ],
        notes=[
            "若两叉线共享一条成员直线或四线共点等，交点会重合/退化，配对关系也相应退化。",
            "输出合点若四点全实则绘制为四点；本演示四条线一般位置，四个交点全为实点。",
        ],
        related=["qu-dot", "cross-line", "qd_d4_d_d_d_d", "dd_deriv_qd"],
    ),
    spec(
        "qd_ins_x_c",
        "合点·叉线与曲线交点",
        "叉线两条成员直线分别与圆锥曲线交于一个骈点，两个骈点组成合点（按分支分组）。",
        r"""<p>对叉线 \(X=\{l_1,l_2\}\) 与圆锥曲线 \(Q\)，分别求</p>
\[
D_1=Q\cap l_1,\qquad D_2=Q\cap l_2,\qquad Q_{\text{int}}=\{D_1,D_2\}.
\]
<p>每个骈点的两个分点都位于叉线的同一支上；交换两成员直线只会交换两个骈点，交换单支内交点的 p/q 槽不改变骈点，因此该分组是叉线结构内生的。</p>""",
        [
            "H1 : d_xy_f_f 0 -2 # hidden",
            "H2 : d_xy_f_f 0 2 # hidden",
            "lx : l_join_d_d H1 H2 # hidden",
            "H3 : d_xy_f_f -2 0 # hidden",
            "H4 : d_xy_f_f 2 0 # hidden",
            "ly : l_join_d_d H3 H4 # hidden",
            "X : x_pair_l_l lx ly # hidden",
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "Q : qd_ins_x_c X C # sun",
        ],
        notes=[
            "每条支上的交点可能是复点/重切点；只要任一成员交点非实，整个合点默认不绘制，但两个骈点仍可分别提取。",
            "对退化曲线或直线过叉线中心等情况，交骈点按代数重数退化。",
        ],
        related=["qu-dot", "cross-line", "du-dot", "dd_ins_c_l"],
    ),
    spec(
        "qd_meet_dx_l",
        "合点·骈叉线与直线交点",
        "骈叉线的四条成员直线与一条直线相交，按每条叉线分组组成两个骈点。",
        r"""<p>对骈叉线 \(DX=\{X_1,X_2\}\)（每个 \(X_i\) 含两条直线）与直线 \(s\)：</p>
\[
D_i = X_i\cap s=\{l_{i,1}\cap s,\ l_{i,2}\cap s\},\qquad
Q=\{D_1,D_2\}.
\]
<p>每个骈点的两个分点是同一叉线两条成员直线与 s 的交点；整个合点共四个交点。</p>""",
        [
            "A1 : d_xy_f_f -1.5 -2 # hidden",
            "A2 : d_xy_f_f -1.5 2 # hidden",
            "lx1 : l_join_d_d A1 A2 # hidden",
            "B1 : d_xy_f_f 1.5 -2 # hidden",
            "B2 : d_xy_f_f 1.5 2 # hidden",
            "lx2 : l_join_d_d B1 B2 # hidden",
            "S1 : x_pair_l_l lx1 lx2 # hidden",
            "C1 : d_xy_f_f -2 -1 # hidden",
            "C2 : d_xy_f_f 2 -1 # hidden",
            "ly1 : l_join_d_d C1 C2 # hidden",
            "D1 : d_xy_f_f -2 1 # hidden",
            "D2 : d_xy_f_f 2 1 # hidden",
            "ly2 : l_join_d_d D1 D2 # hidden",
            "S2 : x_pair_l_l ly1 ly2 # hidden",
            "DX : dx_pair_x_x S1 S2 # hidden",
            "P1 : d_xy_f_f -2 -1 # hidden",
            "P2 : d_xy_f_f 2 1 # hidden",
            "l : l_join_d_d P1 P2 # forest",
            "Q : qd_meet_dx_l DX l # sun",
        ],
        notes=[
            "s 平行于某成员直线时对应交点为无穷远点；s 经过某个叉线中心时对应骈点出现重合重根。",
            "多条成员直线共点或重合时按全函数传播退化。",
        ],
        related=["qu-dot", "du-cross-line", "cross-line"],
    ),
    spec(
        "dx_pair_x_x",
        "骈叉线·两叉线",
        "把两条叉线组成无序骈叉线整体（共四条成员直线）。",
        r"""<p>骈叉线 \(DX=\{X_1,X_2\}\) 是一对叉线；几何上等价于“两条叉线的无序二元组”，绘制时展开为四条直线。它是合点的射影对偶：合点是两个骈点的无序对，骈叉线是两叉线的无序对。</p>""",
        [
            "A1 : d_xy_f_f -1.5 -2 # hidden",
            "A2 : d_xy_f_f -1.5 2 # hidden",
            "l1 : l_join_d_d A1 A2 # hidden",
            "B1 : d_xy_f_f 1.5 -2 # hidden",
            "B2 : d_xy_f_f 1.5 2 # hidden",
            "l2 : l_join_d_d B1 B2 # hidden",
            "S1 : x_pair_l_l l1 l2 # hidden",
            "C1 : d_xy_f_f -2 -1 # hidden",
            "C2 : d_xy_f_f 2 -1 # hidden",
            "m1 : l_join_d_d C1 C2 # hidden",
            "D1 : d_xy_f_f -2 1 # hidden",
            "D2 : d_xy_f_f 2 1 # hidden",
            "m2 : l_join_d_d D1 D2 # hidden",
            "S2 : x_pair_l_l m1 m2 # hidden",
            "DX : dx_pair_x_x S1 S2 # sun",
        ],
        notes=[
            "两成员叉线可共享直线或相同；整体仍保存两个叉线槽位，几何无序。",
            "同义名 <code>dx_x2_x_x</code> 与 <code>dx_pair_x_x</code> 实现相同。",
        ],
        related=["du-cross-line", "cross-line", "dx_join_dd_dd"],
    ),
    spec(
        "dx_join_dd_dd",
        "骈叉线·两骈点连线",
        "两个骈点两两连线，按对应/交叉配对各组成一条叉线，得到骈叉线。",
        r"""<p>设两骈点 \(D_a=\{p,q\}\)、\(D_b=\{r,s\}\)，构造四条连线</p>
\[
l_{11}=pr,\quad l_{22}=qs,\quad l_{12}=ps,\quad l_{21}=qr,
\]
<p>再组成骈叉线</p>
\[
DX=\bigl\{\{l_{11},l_{22}\},\ \{l_{12},l_{21}\}\bigr\}.
\]
<p>每条叉线的两条直线对应一种配对方式；与“两骈点连线的完全四边形”结构相连。</p>""",
        [
            "A : d_xy_f_f -1.5 1.2 # red",
            "B : d_xy_f_f 1.5 1.2 # red",
            "C1 : d_xy_f_f -1 -1.2 # sky",
            "D : d_xy_f_f 1 -1.2 # sky",
            "DD1 : dd_pair_d_d A B # hidden",
            "DD2 : dd_pair_d_d C1 D # hidden",
            "DX : dx_join_dd_dd DD1 DD2 # sun",
        ],
        notes=[
            "若某两点重合则对应连线为零直线；四个点共线时四条连线退化为同一直线/二重结构。",
        ],
        related=["du-cross-line", "du-dot", "dx_pair_x_x", "dx_cross_qd"],
    ),
    spec(
        "dx_directrix_c",
        "骈叉线·全部准线",
        "实焦点对与虚焦点对分别取极线，得到包含四条准线（含复准线）的骈叉线。",
        r"""<p>对两对焦点骈点 \(\{D_{\text{real}},D_{\text{imag}}\}\)，每条焦点取极线成叉线：</p>
\[
X_i=\{Q\,F_{i,1},\ Q\,F_{i,2}\},\qquad
DX=\{X_{\text{real}},X_{\text{imag}}\}.
\]
<p>椭圆/双曲线给出两条实准线与两条复准线；抛物线给出 \(\{d,l_\infty\}\) 与一组复准线。全部四条构成骈叉线，是对偶焦点铅笔的完整产物。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 1.8 0 # hidden",
            "V : d_xy_f_f 0 1.4 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "DX : dx_directrix_c C # red",
            "RD : x_rdirectrix_c C # sun",
        ],
        notes=[
            "对椭圆的虚焦点极线为共轭复直线，整个骈叉线含非实成员，因此默认不绘制；图中用 <code>x_rdirectrix_c</code> 单独显示两条实准线。",
            "抛物线含无穷远直线，实准线对为 {directrix, l∞}。",
        ],
        related=["du-cross-line", "qu-dot", "qd_foci_c", "x_rdirectrix_c"],
    ),
    spec(
        "dx_cross_qd",
        "合点的骈叉线",
        "把合点的四点按另两种交叉配对比作两条叉线，得到骈叉线。",
        r"""<p>对合点 \(Q=\{\{p,q\},\{m,n\}\}\)，构造</p>
\[
X_1=\{p\cup n,\ m\cup q\},\qquad
X_2=\{p\cup m,\ n\cup q\},
\]
<p>骈叉线 \(DX=\{X_1,X_2\}\)。两条叉线的中心分别是合点的两个衍骈分点，因此它与衍骈点、衍线和心点一起构成完全四点形的对角结构。</p>""",
        qbase()
        + [
            "xa : x_pair_l_l ym xm # hidden",
            "xb : x_pair_l_l la lb # hidden",
            "Q : qd_ins_x_x xa xb # red",
            "DX : dx_cross_qd Q # sun",
        ],
        notes=[
            "结果依赖合点配对约定；配对改变时得到的是同一四点集合的另一种对角叉线结构。",
            "若某些交叉线平行则对应叉线中心为无穷远点；成员线重合/点重时自然退化。",
        ],
        related=["du-cross-line", "qu-dot", "dx_join_dd_dd", "dd_deriv_qd"],
    ),
    spec(
        "dx_polar_c_qd",
        "合点的极线骈叉线",
        "合点两个骈点分别关于曲线取极线叉线，得到骈叉线。",
        r"""<p>对圆锥曲线 \(Q\) 与合点 \(\{\{p,q\},\{m,n\}\}\)，</p>
\[
X_i=\{Qp_i,\ Qq_i\}\quad(\text{对应每个骈点的两点}),\qquad
DX=\{X_1,X_2\}.
\]
<p>即先对每个骈点作“骈点极线叉线”，再把两条叉线放入一个骈叉线；配对槽位跟随合点存储。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "C : c_circle_cr_d_f O 1.5 # navy",
            "H1 : d_xy_f_f 0 -2 # hidden",
            "H2 : d_xy_f_f 0 2 # hidden",
            "lx : l_join_d_d H1 H2 # hidden",
            "H3 : d_xy_f_f -2 0 # hidden",
            "H4 : d_xy_f_f 2 0 # hidden",
            "ly : l_join_d_d H3 H4 # hidden",
            "X : x_pair_l_l lx ly # hidden",
            "Q : qd_ins_x_c X C # red",
            "DX : dx_polar_c_qd C Q # sun",
        ],
        notes=[
            "若合点含复点/无穷远点，极线叉线也相应为复/射影直线；实性由成员决定。",
            "与 <code>qd_polar_dx_c</code> 互为对偶阶梯上的反向操作（在非退化曲线上作用于成员线）。",
        ],
        related=["du-cross-line", "qu-dot", "conic-sections", "qd_polar_dx_c"],
    ),
    spec(
        "qd_polar_dx_c",
        "骈叉线的极点合点",
        "骈叉线两条叉线的各两条直线分别取极点，按叉线分组得到合点。",
        r"""<p>对骈叉线 \(DX=\{X_1,X_2\}\)，每个 \(X_i=\{l_{i,1},l_{i,2}\}\) 的两条直线关于曲线 \(Q\) 的极点组成骈点</p>
\[
D_i=\{Q^{-1}l_{i,1},\ Q^{-1}l_{i,2}\},
\]
<p>返回合点 \(\{D_1,D_2\}\)。这是 <code>dd_polar_x_c</code> 在两条叉线组成骈叉线上的提升，与 <code>dx_polar_c_qd</code> 互补。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "C : c_circle_cr_d_f O 1.5 # navy",
            "A1 : d_xy_f_f 1.5 -2 # hidden",
            "A2 : d_xy_f_f 1.5 2 # hidden",
            "lx1 : l_join_d_d A1 A2 # hidden",
            "B1 : d_xy_f_f -1.5 -2 # hidden",
            "B2 : d_xy_f_f -1.5 2 # hidden",
            "lx2 : l_join_d_d B1 B2 # hidden",
            "X1 : x_pair_l_l lx1 lx2 # hidden",
            "C1 : d_xy_f_f -2 1.5 # hidden",
            "C2 : d_xy_f_f 2 1.5 # hidden",
            "ly1 : l_join_d_d C1 C2 # hidden",
            "D1 : d_xy_f_f -2 -1.5 # hidden",
            "D2 : d_xy_f_f 2 -1.5 # hidden",
            "ly2 : l_join_d_d D1 D2 # hidden",
            "X2 : x_pair_l_l ly1 ly2 # hidden",
            "DX : dx_pair_x_x X1 X2 # sky dashed",
            "Q : qd_polar_dx_c DX C # sun",
        ],
        notes=[
            "若骈叉线含无穷远直线或复直线，极点相应为无穷远点/复点；合点若含非实点默认不绘制。",
            "每个骈点按叉线成员分组；交换叉线成员或两叉线不改变几何合点。",
        ],
        related=["qu-dot", "du-cross-line", "conic-sections", "dx_polar_c_qd"],
    ),
]
