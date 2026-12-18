from .common import spec

SPECS = [
    spec(
        "dd_pair_d_d",
        "骈点·两点",
        "把两个点组成一个无序骈点整体。",
        r"""<p>骈点 \(D=\{P,Q\}\) 是两个射影点的无序对：交换两个分点不改变几何对象。它把“直线与圆锥曲线的两个交点”“两焦点对”“圆与圆的两个交点”等天然成对结构作为一等对象保存，不强行给两个点编号。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # red",
            "B : d_xy_f_f 1.5 1 # sky",
            "DD : dd_pair_d_d A B # sun",
        ],
        notes=[
            "两点重合仍是合法骈点（重根情形）；两分点都为零对象时整个骈点绘制作零/跳过。",
            "骈点默认绘制为两个相同的点；交换 A、B 不改变几何结果。",
        ],
        related=["du-dot", "l_line_dd", "d_center_dd"],
    ),
    spec(
        "dd_mid_d_dd",
        "点与骈点的中点骈点",
        "给定点 P 分别与骈点的两个分点取中点，得到新的骈点。",
        r"""<p>对骈点 \(D=\{A,B\}\) 与点 \(P\)，构造</p>
\[
D'=\left\{\frac{P+A}{2},\ \frac{P+B}{2}\right\}.
\]
<p>中点沿用齐次无缩放依赖公式；两个结果仍按骈点保存而不是两个有编号的单点，因此不会出现分支交换问题。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # red",
            "B : d_xy_f_f 1.5 0.5 # sky",
            "DD : dd_pair_d_d A B # hidden",
            "P : d_xy_f_f 0 1.5 # forest",
            "M : dd_mid_d_dd P DD # sun",
        ],
        notes=[
            "两个中点重合（如 P 在某个分点上且 A=B）或出现无穷远/零点时按齐次中点自然退化。",
        ],
        related=["du-dot", "d_mid_d_d", "d_center_dd"],
    ),
    spec(
        "dd_ins_c_l",
        "曲线与直线交骈点",
        "直线与圆锥曲线的两个交点整体，实数、复共轭、相切重根统一返回骈点。",
        r"""<p>直线 \(l\) 与圆锥曲线 \(Q\) 的交点由把 \(l\) 参数化代入二次型得到的二元齐次二次方程给出，在复射影直线上按重数计恰好两个交点。内核不显式解二次方程，而是构造矩阵</p>
\[
B=[l]_\times^{\mathsf T}Q[l]_\times,
\]
<p>其中 \([l]_\times\) 是叉乘矩阵。可以验证 \(B l=0\) 且当 \(Q\) 对称时求得秩 1 矩阵 \(M=B+\alpha[l]_\times\)（\(\alpha=\sqrt{-B_{kk}}/l_k\)）分解为两条直线之积，从而读出两个交点。全过程只用平方根与秩 1 分解，没有除零和分支。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "L1 : d_xy_f_f -2 0.4 # hidden",
            "L2 : d_xy_f_f 2 0.4 # hidden",
            "l : l_join_d_d L1 L2 # forest",
            "DD : dd_ins_c_l C l # sun",
        ],
        notes=[
            "相切时两个分点重合（重根）；相离时得到一对共轭复点，整个骈点不绘制但下游仍可使用。",
            "两交点在几何上无序，因此不要依赖输出骈点内部 p/q 顺序；需要拆成点时请看分支警告。",
            "等价变体 <code>dd_ins_l_c</code> 实参顺序为“直线、曲线”。",
        ],
        related=["du-dot", "d_d_ins_c_l", "dd_ins_c_c"],
    ),
    spec(
        "dd_ins_c_c",
        "两圆交骈点",
        "两个圆的交点整体：先求根轴，再与第一个圆求交。",
        r"""<p>圆 \(C_1,C_2\) 的公共点必在根轴 \(l=\operatorname{axis}(C_1,C_2)\) 上，因此</p>
\[
C_1\cap C_2 = C_1\cap l,
\]
<p>返回骈点。这样两圆相交、相切、相离与同心都统一处理：相离得到共轭复点；相切得到重根；同心相异两圆的根轴是无穷远直线 \(z=0\)，与圆交于虚圆点对 \(\{I,J\}\)；重合圆根轴为零直线，交点为双零点。</p>""",
        [
            "O1 : d_xy_f_f -0.8 0 # hidden",
            "O2 : d_xy_f_f 0.8 0 # hidden",
            "C1 : c_circle_cr_d_f O1 1.5 # navy",
            "C2 : c_circle_cr_d_f O2 1.5 # forest",
            "DD : dd_ins_c_c C1 C2 # sun",
        ],
        notes=[
            "接口按圆的系数公式计算根轴，不检查成员真的是圆；非圆成员只是代数延拓。",
            r"同心相异两圆返回 \(\{I,J\}\)；两圆重合时根轴为零直线，返回零点骈点。",
        ],
        related=["du-dot", "dd_ins_c_l", "l_radaxis_c_c"],
    ),
    spec(
        "dd_inf_c",
        "曲线与无穷远线交骈点",
        "圆锥曲线与无穷远直线的两个交点，用于射影分类与渐近方向。",
        r"""<p>与无穷远直线 \(l_\infty=(0:0:1)\) 求交得到</p>
\[
D_\infty(Q)=\{Q\cap l_\infty\}.
\]
<p>交点类型决定仿射分类：椭圆给出一对共轭复无穷远点；双曲线给出两个相异实无穷远点（对应两条渐近方向）；抛物线给出一个二重实无穷远点（无穷远直线是它的切线）；退化曲线给出对应退化交点。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 1.8 0 # hidden",
            "V : d_xy_f_f 0 1 # hidden",
            "C : c_conic_cdh_d_d_d O U V # navy",
            "DD : dd_inf_c C # sun",
            "ASY : x_asy_c C # sky dashed",
        ],
        notes=[
            "双曲线的无穷远点与渐近方向对应；默认仿射视图不绘制无穷远点，图中用渐近线辅助观察。",
            "椭圆或抛物线的无穷远点可能为复点/二重点，仍然返回合法骈点；零曲线为零骈点。",
        ],
        related=["du-dot", "x_asy_c", "conic-sections"],
    ),
    spec(
        "dd_rfoci_c",
        "圆锥曲线实焦点对",
        "由对偶焦点铅笔得到的主（实）焦点对；抛物线返回有限焦点与轴无穷远点。",
        r"""<p>圆锥曲线的焦点由过虚圆点 \(I,J\) 的四条切线两两交点定义。等价地，在对偶平面求解铅笔</p>
\[
\det(Q^*-\lambda\,C_\infty^*)=0,\qquad C_\infty^*=\operatorname{diag}(1,1,0).
\]
<p>两个齐次根各给出一个秩 2 对偶二次型，分解为两条直线后在线空间中读出两个“焦点”（直线坐标 ↔ 点坐标）。<code>conic_foci_pair</code> 先按实性排序，本方法取第 \(0\) 个（实焦点对）：</p>
<ul>
<li>椭圆/双曲线：两个实焦点 \(\{F_1,F_2\}\)；</li>
<li>抛物线：\(\{F,\;P_\infty\}\)，其中 \(F\) 为有限焦点，\(P_\infty\) 为与无穷远直线的切点/轴方向无穷远点；</li>
<li>圆：焦点对缩并为圆心重根对。</li>
</ul>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # red",
            "V : d_xy_f_f 0 1.5 # sky",
            "C : c_conic_cde_d_d_d O U V # navy",
            "FF : dd_rfoci_c C # sun",
        ],
        notes=[
            "抛物线返回的骈点含一个无穷远点，这是统一对偶束的结果而非错误；若只需有限焦点可用轴/顶点等提取配合。",
            "圆的两个分点缩并到圆心（重根）；复曲线的“实焦点对”按代码中的非实数排序规则返回。",
        ],
        related=["du-dot", "qd_foci_c", "x_rdirectrix_c", "conic-sections"],
    ),
    spec(
        "dd_pair1_qd",
        "合点第一骈点",
        "按合点存储约定取第一个骈点 {p,q}。",
        r"""<p>合点按存储保存两个骈点：\(D_1=\{p,q\}\) 与 \(D_2=\{m,n\}\)。本方法返回第一个 \(D_1\)。几何整体对两个骈点无序，但“第一/第二”是存储槽位概念；只有在配对确知（如 <code>qd_dd2</code> 或 <code>qd_d4</code> 的输入约定）时，名字才有明确对应。</p>""",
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
            "Q : qd_ins_x_x xa xb # hidden",
            "D1 : dd_pair1_qd Q # sun",
        ],
        notes=[
            "对合点求交/换构造方式可能交换两个骈点的存储槽；不要把“第一骈点”当成几何上唯一的分组。",
            "需要无序访问两骈点时，可同时保留两个输出或直接使用合点整体。",
        ],
        related=["qu-dot", "dd_pair2_qd", "qd_dd2_dd_dd"],
    ),
    spec(
        "dd_pair2_qd",
        "合点第二骈点",
        "按合点存储约定取第二个骈点 {m,n}。",
        r"""<p>返回合点 \(Q=\{\{p,q\},\{m,n\}\}\) 的第二个存储骈点 \(D_2=\{m,n\}\)。它与第一骈点一起构成完整合点；槽位依赖构造时的配对与存储顺序，而不是四点集合的几何不变量。</p>""",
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
            "Q : qd_ins_x_x xa xb # hidden",
            "D2 : dd_pair2_qd Q # sun",
        ],
        notes=["与第一骈点一样，输出槽位无几何排序意义；在配对契约明确时使用。"],
        related=["qu-dot", "dd_pair1_qd", "qd_dd2_dd_dd"],
    ),
    spec(
        "dd_deriv_qd",
        "合点衍骈点",
        "由完全四点形对角线交叉配对得到的两个对角点，依赖合点配对约定。",
        r"""<p>对合点 \(Q=\{\{p,q\},\{m,n\}\}\)，定义两个交叉连线交点</p>
\[
X_1=(p\cup n)\cap(m\cup q),\qquad
X_2=(p\cup m)\cap(n\cup q),
\]
<p>它们组成衍骈点 \(D_{\mathrm{der}}=\{X_1,X_2\}\)。结合心点 \(C=(p\cup q)\cap(m\cup n)\)，三者是四点完全四点形的三个对角点。结果取决于合点的配对约定；交换合点内两骈点或骈点内两点不改变无序衍骈点。</p>""",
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
            "DD : dd_deriv_qd Q # sun",
        ],
        notes=[
            "合点换一种配对会得到完全四点形的另一个对角点对；本方法只使用合点内已确定的配对。",
            "衍点可能落在无穷远（两连线平行）或与心点/原顶点重合，仍按公式返回合法骈点。",
        ],
        related=["qu-dot", "l_deriv_qd", "d_center_qd", "dx_cross_qd"],
    ),
    spec(
        "dd_meet_x_l",
        "叉线与直线交骈点",
        "叉线两条成员直线分别与一条直线相交，两个交点组成骈点。",
        r"""<p>对叉线 \(X=\{l,m\}\) 与直线 \(s\)，返回</p>
\[
D=\{\,l\cap s,\; m\cap s\,\}.
\]
<p>两个交点是骈点的两个分点，无序；当 \(s\) 经过叉线中心（自交点）时两交点重合于该中心；当 \(s\) 平行于某成员直线时对应交点为无穷远点。</p>""",
        [
            "A : d_xy_f_f -2 -1 # hidden",
            "B : d_xy_f_f 2 1 # hidden",
            "l1 : l_join_d_d A B # navy",
            "C : d_xy_f_f -2 1 # hidden",
            "D : d_xy_f_f 2 -1 # hidden",
            "l2 : l_join_d_d C D # forest",
            "X : x_pair_l_l l1 l2 # hidden",
            "E : d_xy_f_f -2 0.8 # hidden",
            "F : d_xy_f_f 2 0.8 # hidden",
            "s : l_join_d_d E F # sky dashed",
            "DD : dd_meet_x_l X s # sun",
        ],
        notes=[
            "交点骈点两个分点与叉线两成员直线一般无固定顺序；若两直线是平行线对，则两个交点分别落在两支上。",
            "等价变体 <code>dd_meet_l_x</code> 实参顺序为“直线、叉线”。",
        ],
        related=["du-dot", "cross-line", "dd_meet_l_x"],
    ),
    spec(
        "dd_center_dx",
        "骈叉线双中心",
        "骈叉线包含两条叉线，各自中心组成一个骈点。",
        r"""<p>骈叉线 \(DX=\{X_1,X_2\}\)，其中每个 \(X_i=\{l_i,m_i\}\) 是叉线。各自中心为</p>
\[
C_i = l_i\cap m_i,
\]
<p>输出骈点 \(\{C_1,C_2\}\)。这是“叉线中心”操作在骈叉线上的提升。</p>""",
        [
            "A1 : d_xy_f_f -2 -2 # hidden",
            "A2 : d_xy_f_f 2 2 # hidden",
            "l1 : l_join_d_d A1 A2 # hidden",
            "B1 : d_xy_f_f -2 2 # hidden",
            "B2 : d_xy_f_f 2 -2 # hidden",
            "l2 : l_join_d_d B1 B2 # hidden",
            "X1 : x_pair_l_l l1 l2 # hidden",
            "C1p : d_xy_f_f 1 -2 # hidden",
            "C2p : d_xy_f_f 1 2 # hidden",
            "m1 : l_join_d_d C1p C2p # hidden",
            "D1p : d_xy_f_f -2 1 # hidden",
            "D2p : d_xy_f_f 2 1 # hidden",
            "m2 : l_join_d_d D1p D2p # hidden",
            "X2 : x_pair_l_l m1 m2 # hidden",
            "DX : dx_pair_x_x X1 X2 # hidden",
            "DD : dd_center_dx DX # sun",
        ],
        notes=[
            "每个叉线的成员直线平行时对应中心为无穷远点；某成员为零直线时零对象传播。",
        ],
        related=["du-cross-line", "d_center_x", "dx_pair_x_x"],
    ),
    spec(
        "dd_polar_x_c",
        "叉线极点骈点",
        "叉线两条成员直线分别关于圆锥曲线取极点，组成骈点。",
        r"""<p>对叉线 \(X=\{l,m\}\) 与圆锥曲线 \(Q\)，</p>
\[
D=\{\,Q^{-1}l,\ Q^{-1}m\,\}\propto\{\operatorname{adj}(Q)l,\operatorname{adj}(Q)m\}.
\]
<p>它是点极线操作的对偶提升，也是合点极线、骈叉线极点阶梯中的一层；两条极线可能重合、为无穷远或零点。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "A1 : d_xy_f_f -2 -2 # hidden",
            "A2 : d_xy_f_f 2 2 # hidden",
            "l1 : l_join_d_d A1 A2 # forest",
            "B1 : d_xy_f_f -2 2 # hidden",
            "B2 : d_xy_f_f 2 -2 # hidden",
            "l2 : l_join_d_d B1 B2 # ube",
            "X : x_pair_l_l l1 l2 # hidden",
            "DD : dd_polar_x_c X C # sun",
        ],
        notes=[
            "零直线关于曲线的极点为零点；退化圆锥曲线使用伴随矩阵，可能产生零点/非唯一极点。",
        ],
        related=["du-dot", "cross-line", "x_polar_c_dd", "conic-sections"],
    ),
    spec(
        "x_pair_l_l",
        "叉线·两线",
        "把两条直线组成无序叉线整体。",
        r"""<p>叉线 \(X=\{l,m\}\) 是两条射影直线的无序对。它是骈点 \(\{P,Q\}\) 的射影对偶：点↔线、连线↔交点。两条直线不必相交于有限点；平行线对仍是合法叉线，中心在无穷远。</p>""",
        [
            "A : d_xy_f_f -2 -1 # hidden",
            "B : d_xy_f_f 2 1 # hidden",
            "l : l_join_d_d A B # navy",
            "C : d_xy_f_f -2 1 # hidden",
            "D : d_xy_f_f 2 -1 # hidden",
            "m : l_join_d_d C D # forest",
            "X : x_pair_l_l l m # sun",
        ],
        notes=[
            "不要求两条成员直线相异：两成员相同时中心为线上任意点/零点；叉线仍按存储两条直线保存。",
            "等价同义名 <code>x_l2_l_l</code> 与 <code>x_pair_l_l</code> 实现完全相同。",
        ],
        related=["cross-line", "x_d4_d_d_d_d", "l_l_dissoc_x"],
    ),
    spec(
        "x_d4_d_d_d_d",
        "叉线·四点",
        "由两组点各自连线得到叉线：{P0P1, P2P3}。",
        r"""<p>对四个点 \(P_0,P_1,P_2,P_3\)，构造两条直线</p>
\[
l=P_0\times P_1,\qquad m=P_2\times P_3,
\]
<p>返回叉线 \(\{l,m\}\)。这是给定四点时最直接的叉线构造；交换同组两点不改变直线，交换两组只改变叉线存储成员顺序。</p>""",
        [
            "A : d_xy_f_f -2 -1 # red",
            "B : d_xy_f_f 2 1 # red",
            "C1 : d_xy_f_f -2 1 # sky",
            "D : d_xy_f_f 2 -1 # sky",
            "X : x_d4_d_d_d_d A B C1 D # sun",
        ],
        notes=[
            "同组两点重合时对应成员为零直线，整个叉线绘制为退化/零对象；两直线平行时中心在无穷远。",
        ],
        related=["cross-line", "x_pair_l_l", "x_d3_d_d_d"],
    ),
    spec(
        "x_d3_d_d_d",
        "叉线·三点",
        "以第一点为中心、分别过第二与第三点的两条直线组成叉线。",
        r"""<p>给定中心点 \(O\) 与两个点 \(P,Q\)，构造</p>
\[
X=\{O P,\ O Q\}=\{O\times P,\ O\times Q\}.
\]
<p>两条成员直线天然共点于 \(O\)，即叉线中心就是第一点 \(O\)。若 \(P=O\) 或 \(Q=O\)，对应成员直线为零直线。</p>""",
        [
            "O : d_xy_f_f 0 0 # red",
            "P : d_xy_f_f 2 1 # sky",
            "Q : d_xy_f_f -1 2 # forest",
            "X : x_d3_d_d_d O P Q # sun",
        ],
        notes=["第一点同时是叉线中心；若第二/第三点与第一点重合，对应直线为零直线。"],
        related=["cross-line", "x_d4_d_d_d_d", "x_join_d_dd"],
    ),
    spec(
        "x_join_d_dd",
        "叉线·点与骈点连线",
        "点 P 与骈点两个分点分别连线组成叉线。",
        r"""<p>对点 \(P\) 与骈点 \(D=\{A,B\}\)，构造</p>
\[
X=\{P A,\ P B\}.
\]
<p>若 \(P\) 不在 \(AB\) 上，这两条直线以 \(P\) 为叉线中心；是“过一点作向骈点两端的线对”的自然整体。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # hidden",
            "B : d_xy_f_f 1.5 0.5 # hidden",
            "DD : dd_pair_d_d A B # hidden",
            "P : d_xy_f_f 0 1.5 # red",
            "X : x_join_d_dd P DD # sun",
        ],
        notes=["P 等于 A 或 B 时对应成员直线为零直线；两成员线重合（P 与 D 共线）时叉线退化为二重线结构。"],
        related=["cross-line", "du-dot", "x_d3_d_d_d"],
    ),
    spec(
        "x_tangent_d_c",
        "过点作曲线切线对",
        "过点 P 向圆锥曲线作两条切线，组成叉线（实数、复切线、重切线统一）。",
        r"""<p>过点 \(P\) 的切线 \(\mathbf l\) 满足切点在曲线上且过 \(P\)，即 \(\mathbf l^{\mathsf T}Q^{-1}\mathbf l=0\) 且 \(\mathbf l^{\mathsf T}P=0\)。消元后得到退化二次型</p>
\[
D_Q(P)=(P^{\mathsf T}QP)\,Q-(QP)(QP)^{\mathsf T},
\]
<p>其秩 2 分解给出两条切线组成的叉线。点 P 在曲线外时得到两条实切线；在曲线内时得到共轭复切线（不绘制）；在曲线上时得到该点切线的二重线。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "P : d_xy_f_f 2 2 # red",
            "X : x_tangent_d_c P C # sun",
        ],
        notes=[
            "点 P 在曲线上时两条切线重合为该点的二重切线；在实椭圆内部时两条切线为共轭复直线，整个叉线不绘制。",
            "等价变体 <code>x_tangent_c_d</code> 实参顺序为“曲线、点”。",
        ],
        related=["cross-line", "conic-sections", "l_polar_d_c", "qd_vertices_c"],
    ),
    spec(
        "x_polar_c_dd",
        "骈点的极线叉线",
        "骈点两个分点分别关于圆锥曲线取极线，组成叉线。",
        r"""<p>对圆锥曲线 \(Q\) 与骈点 \(D=\{P_1,P_2\}\)，</p>
\[
X=\{Q P_1,\ Q P_2\}.
\]
<p>若骈点是直线∩曲线的交点对，则得到两条对应极线组成的叉线；它和极点/极线对偶及合点极线构造相连。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "A : d_xy_f_f -2 0.5 # hidden",
            "B : d_xy_f_f 2 0.5 # hidden",
            "l : l_join_d_d A B # forest",
            "DD : dd_ins_c_l C l # red",
            "X : x_polar_c_dd C DD # sun",
        ],
        notes=[
            "骈点含复点或无穷远点时，两条极线仍按复/射影直线计算；实性由成员直线共同决定。",
            "等价变体 <code>x_polar_dd_c</code> 实参顺序为“骈点、圆锥曲线”。",
        ],
        related=["cross-line", "du-dot", "conic-sections", "x_polar_dd_c"],
    ),
    spec(
        "x_asy_c",
        "圆锥曲线渐近线",
        "曲线与无穷远线交点的两条极线：双曲线给实渐近线，椭圆给共轭复渐近线，抛物线重合为无穷远直线。",
        r"""<p>先求 \(D_\infty=\{Q\cap l_\infty\}=\{P_1,P_2\}\)，再取两点极线组成叉线：</p>
\[
X_{\text{asy}}=\{QP_1,\ QP_2\}.
\]
<p>对双曲线，两个无穷远实点的极线就是两条渐近线；对椭圆，两个共轭复无穷远点的极线为共轭复渐近线；对抛物线，无穷远相切于二重实点 \(P_\infty\)，其极线为无穷远直线（两条成员线重合并落在无穷远）。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 1.5 0 # hidden",
            "V : d_xy_f_f 0 1 # hidden",
            "C : c_conic_cdh_d_d_d O U V # navy",
            "X : x_asy_c C # sun",
        ],
        notes=[
            "椭圆与虚曲线的渐近线为复直线，默认不绘制；抛物线的渐近线退化为无穷远直线，仿射视图不可见。",
            "退化圆锥曲线可能给出退化叉线或零对象。",
        ],
        related=["conic-sections", "cross-line", "dd_inf_c"],
    ),
    spec(
        "x_axes_c",
        "圆锥曲线主轴对",
        "中心二次曲线的两条对称轴；抛物线给出轴与无穷远直线；圆取过圆心的坐标轴。",
        r"""<p>主轴方向是满足“相互正交且关于曲线共轭”的两个方向。对轴对齐坐标下的二次型 \(A x^2+2Bxy+C y^2+\cdots\)，主方向由正交条件与共轭条件联立得到</p>
\[
B\,dx^2-(A-C)\,dx\,dy-B\,dy^2=0.
\]
<p>解出两个方向无穷远点 \(d_1,d_2\)，主轴就是它们的极线 \(l_i=Qd_i\)：</p>
\[
X_{\text{axes}}=\{Qd_1,\ Qd_2\}.
\]
<p>抛物线因中心在无穷远，自动得到有限对称轴与 \(l_\infty\)；圆因任意方向皆共轭，代码固定取过圆心的 \(x=0\) 与 \(y=0\) 两条坐标轴方向。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "P1 : d_xy_f_f 1.8 0.6 # red",
            "P2 : d_xy_f_f -0.5 1.2 # sky",
            "C : c_conic_cde_d_d_d O P1 P2 # navy",
            "X : x_axes_c C # sun",
        ],
        notes=[
            "圆具有旋转对称性，主轴不唯一；实现选择与坐标轴平行的两条直径，这是坐标约定的破缺。",
            "复圆锥曲线/退化曲线的主轴公式继续成立，但可能为复直线对或退化叉线。",
        ],
        related=["conic-sections", "cross-line", "l_conjdiam_c_l", "circular-points"],
    ),
    spec(
        "x_rdirectrix_c",
        "圆锥曲线实准线对",
        "实焦点对的两点极线组成叉线；抛物线返回 {准线, 无穷远直线}。",
        r"""<p>准线是焦点的极线：若实焦点对为 \(D=\{F_1,F_2\}\)，则</p>
\[
X_{\text{dir}}=\{QF_1,\ QF_2\}.
\]
<p>椭圆与双曲线有两个有限实焦点，得到两条实准线；抛物线实焦点对为 \(\{F,P_\infty\}\)，其极线分别为有限准线与 \(l_\infty\)（因为 \(P_\infty\) 在曲线上，极线是该点切线 \(l_\infty\)）。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 1.8 0 # red",
            "V : d_xy_f_f 0 1.4 # sky",
            "C : c_conic_cde_d_d_d O U V # navy",
            "X : x_rdirectrix_c C # sun",
        ],
        notes=[
            "抛物线返回的叉线含无穷远直线（不可见），另一条成员是实际准线。",
            "椭圆/双曲线以外或复曲线仍按实焦点对极线返回，可能含复直线或退化。",
        ],
        related=["conic-sections", "dd_rfoci_c", "dx_directrix_c"],
    ),
    spec(
        "x_asxline_c",
        "退化曲线分解为叉线",
        "把秩 2 退化圆锥曲线分解为两条直线的叉线，秩 1 时返回二重线。",
        r"""<p>对退化圆锥曲线 \(Q\) 做对称合同对角化并清除交叉项，将二次型写成两线性因子乘积。秩 2 时得到两条相异直线 \(\{l,m\}\)；秩 1 时退化返回两条相同的二重直线 \(\{l,l\}\)。这是四点/四点形等退化曲线求组成线的核心步骤。</p>""",
        [
            "A1 : d_xy_f_f -2 -2 # hidden",
            "A2 : d_xy_f_f 2 2 # hidden",
            "l1 : l_join_d_d A1 A2 # hidden",
            "B1 : d_xy_f_f -2 2 # hidden",
            "B2 : d_xy_f_f 2 -2 # hidden",
            "l2 : l_join_d_d B1 B2 # hidden",
            "X : x_pair_l_l l1 l2 # hidden",
            "C : c_asconic_x X # hidden",
            "Y : x_asxline_c C # sun",
        ],
        notes=[
            "数学前提是曲线退化（秩 ≤2）；对非退化曲线，分解过程可能失败并返回零叉线或代数值，不具几何分解意义。",
            "秩 1 二重直线返回两条相同成员；复共轭线对同样可被分解为复直线。",
        ],
        related=["conic-sections", "cross-line", "c_asconic_x", "l_asline_c"],
    ),
    spec(
        "x_perp_dd_l",
        "过骈点两分点的垂线对",
        "骈点两个分点分别作给定直线的垂线，组成叉线。",
        r"""<p>对骈点 \(D=\{P,Q\}\) 与直线 \(l\)，构造</p>
\[
X=\{l_{\perp}(P),\ l_{\perp}(Q)\}.
\]
<p>其中 \(l_{\perp}(P)\) 是过 \(P\) 且垂直于 \(l\) 的直线。两条结果直线彼此平行（共享 \(l\) 的法向），因此叉线中心落在 \(l\) 的法向无穷远点。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # red",
            "B : d_xy_f_f 1.5 0.5 # sky",
            "DD : dd_pair_d_d A B # hidden",
            "L1 : d_xy_f_f -2 1 # hidden",
            "L2 : d_xy_f_f 2 1 # hidden",
            "l : l_join_d_d L1 L2 # forest dashed",
            "X : x_perp_dd_l DD l # sun",
        ],
        notes=["若 l 为无穷远直线或骈点分点在无穷远，按垂线构造自然得到零/退化直线。"],
        related=["cross-line", "du-dot", "x_par_dd_l"],
    ),
    spec(
        "x_par_dd_l",
        "过骈点两分点的平行线对",
        "骈点两个分点分别作给定直线的平行线，组成叉线。",
        r"""<p>对骈点 \(D=\{P,Q\}\) 与直线 \(l\)，构造</p>
\[
X=\{l_{\parallel}(P),\ l_{\parallel}(Q)\}.
\]
<p>每条成员直线连接分点与 \(l\) 的方向无穷点，因此两条直线平行，中心为 \(l\) 的方向无穷远点。它们与 \(l\) 的平行方向共同形成仿射平行线束。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # red",
            "B : d_xy_f_f 1.5 0.5 # sky",
            "DD : dd_pair_d_d A B # hidden",
            "L1 : d_xy_f_f -2 0 # hidden",
            "L2 : d_xy_f_f 2 1 # hidden",
            "l : l_join_d_d L1 L2 # forest dashed",
            "X : x_par_dd_l DD l # sun",
        ],
        notes=["与平行线构造共享退化：l 为无穷远直线或分点在其方向无穷远点时产生零直线。"],
        related=["cross-line", "du-dot", "x_perp_dd_l"],
    ),
]
