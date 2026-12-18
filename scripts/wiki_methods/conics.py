from .common import spec

SPECS = [
    spec(
        "c_circle_cp_d_d",
        "圆·圆心+圆上一点",
        "以给定圆心与圆上一点确定圆，等价于过该点的等距轨迹。",
        r"""<p>设圆心 \(O=(x_0:y_0:z_0)\)、圆上一点 \(P=(x_1:y_1:z_1)\)。圆是过虚圆点 \(I,J\) 且过 \(P\) 的广义圆，系数由齐次闭式给出：</p>
\[
A=C=z_0z_1^2,\qquad D=-x_0z_1^2,\qquad E=-y_0z_1^2,
\]
\[
F=2(x_0x_1+y_0y_1)z_1-z_0(x_1^2+y_1^2),
\]
<p>对应方程 \(A(x^2+y^2)+2Dxz+2Eyz+Fz^2=0\)。取仿射代表元 \(z_0=z_1=1\) 时就是通常的 \((x-x_0)^2+(y-y_0)^2=(x_1-x_0)^2+(y_1-y_0)^2\)。圆心在无穷远（\(z_0=0\)）时平滑退化为广义直线。</p>""",
        [
            "O : d_xy_f_f 0 0 # red",
            "P : d_xy_f_f 1.8 0.5 # sky",
            "C : c_circle_cp_d_d O P # navy",
        ],
        notes=[
            r"圆心在无穷远（\(z_0=0\)）时退化为过 P 且法向为 \((x_0,y_0)\) 的广义直线。",
            "两点重合时得到点圆（半径 0，退化过圆心的两条迷向直线）。",
        ],
        related=["circular-points", "c_circle_cr_d_f", "c_circle_3d_d_d_d"],
    ),
    spec(
        "c_circle_3d_d_d_d",
        "三点定圆",
        "过三个非共线点的圆，齐次 4×4 行列式闭式解。",
        r"""<p>圆要求二次项满足 \(A=C,\ B=0\)，即只含 \(x^2+y^2\) 二次项。代入三个点并列出行列式条件</p>
\[
\det\begin{pmatrix}
x_i^2+y_i^2 & x_i z_i & y_i z_i & z_i^2
\end{pmatrix}_{i=1..3,\ \text{附加点}}=0,
\]
<p>展开即得圆系数 \((A,D,E,F)\)。三点共线时二次项系数 \(A=0\)，退化直线与 \(l_\infty\) 的并；存在重合点时行列式全零，返回零曲线。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # red",
            "B : d_xy_f_f 1.5 -0.5 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "Circ : c_circle_3d_d_d_d A B C # navy",
        ],
        notes=[
            r"三点共线时输出广义直线（\(A=0\)，即直线 ∪ 无穷远直线），不会失败。",
            "重合点导致零曲线。",
        ],
        related=["c_circle_cp_d_d", "c_circle_3l_l_l_l", "c_circumcircle_td"],
    ),
    spec(
        "c_circle_3l_l_l_l",
        "三线内切圆",
        "由三条直线两两交点构成三角形，再按内心 + 垂足构造内切圆。",
        r"""<p>三线两两相交得到三个顶点 \(V_1=l_2\cap l_3,\ V_2=l_3\cap l_1,\ V_3=l_1\cap l_2\)，组成汆点三角形 \(T\)。内核调用 <code>Tdot::incircle</code>：</p>
\[
I=\frac{aV_1+bV_2+cV_3}{a+b+c},\qquad C=\text{circle}(I,\ \operatorname{foot}(I, l_2l_3)).
\]
<p>对实数非退化三角形，这给出唯一的内切圆；复三角形沿用同一主值长度分支。三线共点、两线平行等退化情形自然传播为零/退化对象。</p>""",
        [
            "A : d_xy_f_f -2 0 # hidden",
            "B : d_xy_f_f 2 0 # hidden",
            "l1 : l_join_d_d A B # navy",
            "C1 : d_xy_f_f 0 -2 # hidden",
            "D1 : d_xy_f_f 0 2 # hidden",
            "l2 : l_join_d_d C1 D1 # forest",
            "E1 : d_xy_f_f 2 0 # hidden",
            "F1 : d_xy_f_f 0 2 # hidden",
            "l3 : l_join_d_d E1 F1 # ube",
            "C : c_circle_3l_l_l_l l1 l2 l3 # sun",
        ],
        notes=[
            "三条直线一般定义四个相切圆（内心 + 三个旁心）；在实数三角形中本方法固定选内部内心分支。",
            "直线顺序改变几何内切圆不变（实三角形边长取正）；复三角形依赖平方根主值分支。",
            "三线共点或两线平行时顶点出现重复/无穷远，圆可能退化或为零对象。",
        ],
        related=["tri-dot", "c_incircle_td", "d_incenter_td"],
        view=(0.7, 0.7, 1.7),
    ),
    spec(
        "c_circle_dia_dd",
        "圆·骈点直径",
        "以骈点两个分点为直径端点的泰勒斯圆。",
        r"""<p>设直径端点为 \(P_1=(x_1:y_1:z_1)\)、\(P_2=(x_2:y_2:z_2)\)。圆上点 \(X=(x:y:z)\) 满足 \(\angle P_1XP_2=90^\circ\)，即两向量垂直；齐次圆方程为</p>
\[
z_1z_2(x^2+y^2)-(x_1z_2+x_2z_1)xz-(y_1z_2+y_2z_1)yz+(x_1x_2+y_1y_2)z^2=0.
\]
<p>在仿射代表元下等价于 \((X-P_1)\cdot(X-P_2)=0\)；圆心是两端点中点、半径是 \(\|P_1-P_2\|/2\)。表达式对两端点严格对称，端点重合时得到点圆。</p>""",
        [
            "A : d_xy_f_f -1.5 0 # red",
            "B : d_xy_f_f 1.5 1 # sky",
            "DD : dd_pair_d_d A B # hidden",
            "C : c_circle_dia_dd DD # navy",
        ],
        notes=["两个端点重合时得到点圆；端点含无穷远/复点时按圆系数公式代数延拓。"],
        related=["du-dot", "c_circle_cp_d_d", "c_circle_cr_d_f"],
    ),
    spec(
        "c_circle_cr_d_f",
        "圆·圆心+半径",
        "以圆心与实半径 r 构造圆（半径平方参与方程）。",
        r"""<p>圆方程为</p>
\[
(x z_0-x_0 z)^2+(y z_0-y_0 z)^2=r^2 z_0^2 z^2.
\]
<p>按齐次展开即</p>
\[
z_0^2(x^2+y^2)-2x_0z_0xz-2y_0z_0yz+(x_0^2+y_0^2-r^2z_0^2)z^2=0.
\]
<p>内核用 \(r^2\) 进入系数，因此 \(r\) 与 \(-r\) 给出同一个圆；\(z_0=0\) 时退化为 \((x_0^2+y_0^2)z^2=0\)。</p>""",
        [
            "O : d_xy_f_f 0.5 -0.2 # red",
            "C : c_circle_cr_d_f O 1.5 # navy",
        ],
        notes=[
            r"半径以字面量给出且只通过 \(r^2\) 进入，负半径与正半径等价；r=0 为点圆。",
            "圆心在无穷远时退化为二重无穷远直线（系数形式）。",
        ],
        related=["c_circle_cp_d_d", "c_asconic_d"],
    ),
    spec(
        "c_conic5d_d_d_d_d_d",
        "圆锥曲线·五点",
        "过五个一般位置点的圆锥曲线，用四点退化圆锥铅笔闭式求解。",
        r"""<p>取前四点构造两个过四点的退化二次曲线：</p>
\[
Q_1=(P_0\cup P_1)(P_2\cup P_3),\qquad Q_2=(P_0\cup P_2)(P_1\cup P_3),
\]
<p>所有过这四点的二次曲线组成铅笔 \(\lambda Q_1+\mu Q_2\)。代入第五点 \(P_4\) 并消去比例得到无除法闭式：</p>
\[
Q=(P_4^{\mathsf T}Q_2P_4)\,Q_1-(P_4^{\mathsf T}Q_1P_4)\,Q_2.
\]
<p>最后做 Frobenius 归一化。全程仅叉积、外积与求值，不需解 6×6 线性方程组。</p>""",
        [
            "A : d_xy_f_f 2 0 # red",
            "B : d_xy_f_f 0 1.5 # red",
            "C1 : d_xy_f_f -2 0 # sky",
            "D : d_xy_f_f 0 -1.5 # sky",
            "E : d_xy_f_f 1.2 1.2 # forest",
            "C : c_conic5d_d_d_d_d_d A B C1 D E # navy",
        ],
        notes=[
            "若四点共线或存在重合点，铅笔退化或行列式为零，结果为退化圆锥曲线或零对象。",
            "五点唯一确定圆锥曲线的前提是一般位置（无三点共线等）；退化时仍返回合法代数对象。",
        ],
        related=["conic-sections", "c_conic5l_l_l_l_l_l"],
    ),
    spec(
        "c_conic5l_l_l_l_l_l",
        "圆锥曲线·五切线",
        "与五条给定直线相切的包络圆锥曲线，用对偶五点公式 + 伴随矩阵。",
        r"""<p>把直线 \(\mathbf l_i\) 看作对偶平面上的点，用五点定曲线公式求出过五个“对偶点”的对偶圆锥曲线 \(Q^*\)，再取伴随矩阵回到原平面：</p>
\[
Q^* = \operatorname{conic5p}(\mathbf l_0,\dots,\mathbf l_4),\qquad Q=\operatorname{adj}(Q^*).
\]
<p>这样 \(\mathbf l_i^{\mathsf T}Q^{-1}\mathbf l_i=0\) 等价于对偶点在对偶曲线上，即原曲线与五条直线相切。与五点构造严格射影对偶，无需解线性方程组。</p>""",
        [
            "A1 : d_xy_f_f 2 -2 # hidden",
            "A2 : d_xy_f_f 2 2 # hidden",
            "l1 : l_join_d_d A1 A2 # navy",
            "B1 : d_xy_f_f -2 -2 # hidden",
            "B2 : d_xy_f_f -2 2 # hidden",
            "l2 : l_join_d_d B1 B2 # navy",
            "C1 : d_xy_f_f -2 1.5 # hidden",
            "C2 : d_xy_f_f 2 1.5 # hidden",
            "l3 : l_join_d_d C1 C2 # navy",
            "D1 : d_xy_f_f -2 -1.5 # hidden",
            "D2 : d_xy_f_f 2 -1.5 # hidden",
            "l4 : l_join_d_d D1 D2 # navy",
            "E1 : d_xy_f_f 0 1.875 # hidden",
            "E2 : d_xy_f_f 2 0.75 # hidden",
            "l5 : l_join_d_d E1 E2 # navy",
            "C : c_conic5l_l_l_l_l_l l1 l2 l3 l4 l5 # sun",
        ],
        notes=[
            "五条切线存在三点共点/重复等退化时对偶曲线退化，伴随矩阵可能再次退化或为零，由全函数约定自然传播。",
            "返回的曲线可能为虚圆锥曲线或点圆等退化类型；本方法不限制实数域。",
        ],
        related=["conic-sections", "c_conic5d_d_d_d_d_d"],
    ),
    spec(
        "c_conic_center_tangent_d_d_d_d",
        "圆锥曲线·中心+切点+切线点+点",
        "给定中心 O、曲线上点 A、切线方向点 T（AT 在 A 处切线）与另一点 B 的唯一中心圆锥曲线。",
        r"""<p>利用中心对称得到 \(A'=2(l_\infty^{\mathsf T}A)O-(l_\infty^{\mathsf T}O)A\)，作直径 \(l=A\times O\)、切线 \(t=A\times T\)，取方向无穷远点并平移得到 \(t'=A'\times(t\times l_\infty)\)。所有以 O 为中心、在 A 处切于 t 的圆锥曲线构成双切铅笔；代入另一点 B 得到无除法组合</p>
\[
Q=(l\cdot B)^2\left(t\,t'^{\mathsf T}+t'\,t^{\mathsf T}\right)
-2\,(t\cdot B)(t'\cdot B)\,(l\,l^{\mathsf T}),
\]
<p>最后做 Frobenius 归一化。当 B 从曲线内部扫过时结果可在椭圆与双曲线之间连续过渡。</p>""",
        [
            "O : d_xy_f_f 0 0 # red",
            "A : d_xy_f_f 2 0 # sky",
            "T : d_xy_f_f 2 1 # hidden",
            "B : d_xy_f_f 0 1.5 # forest",
            "l : l_join_d_d A T # navy dashed",
            "C : c_conic_center_tangent_d_d_d_d O A T B # sun",
        ],
        notes=[
            "B 落在直径 AO 上时退化为二重直径线；B 落在切线 AT 上时退化为平行切线对；B=A 时为零对象。",
            "中心 O 在无穷远时自然得到抛物线型退化，不额外分支。",
        ],
        related=["conic-sections", "c_conic_center3_d_d_d_d"],
        view=(0.4, 0.5, 2.6),
    ),
    spec(
        "c_conic_4pt_tangent_d_d_d_d_d",
        "圆锥曲线·四点+切线点",
        "过四点且在一点处沿指定切线方向的圆锥曲线。",
        r"""<p>设 \(A,B,C,D\) 在曲线上，切线点为 \(T_A\)，则 \(t_A=A\times T_A\) 是 A 处切线。所有过 \(A,B,C\) 且 A 处切于 \(t_A\) 的圆锥曲线构成铅笔</p>
\[
Q(\lambda)=q_1+\lambda q_2,\quad
q_1=t_A l_{BC}^{\mathsf T}+l_{BC}t_A^{\mathsf T},\quad
q_2=l_{AB}l_{AC}^{\mathsf T}+l_{AC}l_{AB}^{\mathsf T}.
\]
<p>代入 \(D\) 得无分母组合</p>
\[
s_1=(l_{AB}\cdot D)(l_{AC}\cdot D),\quad
s_2=(t_A\cdot D)(l_{BC}\cdot D),\quad
Q=s_1q_1-s_2q_2.
\]
<p>输出归一化；对偶形式是四切线+切点。</p>""",
        [
            "A : d_xy_f_f 2 0 # red",
            "B : d_xy_f_f 0 1.5 # red",
            "C1 : d_xy_f_f -2 0 # sky",
            "D : d_xy_f_f 0 -1.5 # sky",
            "T : d_xy_f_f 2 1 # forest",
            "C : c_conic_4pt_tangent_d_d_d_d_d A B C1 D T # navy",
        ],
        notes=[
            "点的顺序很重要：<code>in4</code> 是与 A 连成切线的点；四点中如有重合/三点共线可能退化或为零。",
            "不校验切线点不等于 A；T=A 时切线退化为零，结果通常为零对象。",
        ],
        related=["conic-sections", "c_conic_4l_contact_l_l_l_l_d", "c_conic_3pt_2tangent_d_d_d_d_d"],
    ),
    spec(
        "c_conic_3pt_2tangent_d_d_d_d_d",
        "圆锥曲线·三点+两切线点",
        "过三点并在两点处分别具有给定切线的圆锥曲线。",
        r"""<p>设 \(A,B,C\) 在曲线上，\(T_A,T_B\) 分别为 A、B 处切线上的点，令 \(t_A=A\times T_A,\ t_B=B\times T_B\)。双切圆锥铅笔</p>
\[
q_1=t_A t_B^{\mathsf T}+t_B t_A^{\mathsf T},\qquad q_2=l_{AB}l_{AB}^{\mathsf T},
\]
<p>代入第三点 \(C\)：</p>
\[
s_1=l_{AB}\cdot C,\quad s_2=(t_A\cdot C)(t_B\cdot C),\quad
Q=s_1^2q_1-2s_2q_2.
\]
<p>与四点+切线方法共享退化处理：切线与点配置退化时输出退化曲线或零对象。</p>""",
        [
            "A : d_xy_f_f 2 0 # red",
            "B : d_xy_f_f -2 0 # sky",
            "C1 : d_xy_f_f 0 1.5 # red",
            "TA : d_xy_f_f 2 1 # forest",
            "TB : d_xy_f_f -2 1 # ube",
            "C : c_conic_3pt_2tangent_d_d_d_d_d A B C1 TA TB # navy",
        ],
        notes=[r"\(A=T_A\) 或 \(B=T_B\) 会使对应切线为零直线，结果退化或为零对象。"],
        related=["conic-sections", "c_conic_4pt_tangent_d_d_d_d_d"],
    ),
    spec(
        "c_conic_center3_d_d_d_d",
        "圆锥曲线·中心+三点",
        "以给定中心且过三个点的唯一有心圆锥曲线。",
        r"""<p>由中心 \(O\) 的中心对称得到 \(A'=2\cdot O-A,\ B'=2\cdot O-B\)。四点 \(A,B,A',B'\) 构成中心对称四边形，两对对边给出退化圆锥曲线：</p>
\[
q_1=(AB)\cup(A'B'),\qquad q_2=(AB')\cup(A'B).
\]
<p>所有以 O 为中心且过 A、B 的圆锥曲线在铅笔 \(q_1,q_2\) 中；代入 C 得</p>
\[
s_1=(l_{AB}\cdot C)(l_{A'B'}\cdot C),\quad
s_2=(l_{AB'}\cdot C)(l_{A'B}\cdot C),\quad
Q=s_2q_1-s_1q_2.
\]
<p>其中 \(Q\) 的二次项满足中心条件，输出归一化。</p>""",
        [
            "O : d_xy_f_f 0 0 # red",
            "A : d_xy_f_f 2 0 # sky",
            "B : d_xy_f_f 0 1.5 # sky",
            "C1 : d_xy_f_f 1.2 1.2 # forest",
            "C : c_conic_center3_d_d_d_d O A B C1 # navy",
        ],
        notes=[
            "如果 A、B、O 共线或 C 落在退化直线上，矩阵可能退化或为零。",
            "中心为无穷远时自然退化为抛物线型一般圆锥曲线。",
        ],
        related=["conic-sections", "c_conic_center_tangent_d_d_d_d"],
    ),
    spec(
        "c_conic_4l_contact_l_l_l_l_d",
        "圆锥曲线·四切线+切点",
        "与四条直线相切且在第一切线上给定切点的圆锥曲线（四切线的对偶构造）。",
        r"""<p>这是“四点+切线”的射影对偶：把四条切线 \(\mathbf l_i\) 视为对偶平面上的四个点，把切点 \(T\in l_1\) 视为对偶直线 \(T^*\)，先求对偶圆锥曲线</p>
\[
Q^*=\operatorname{conic}_{4pt+tangent}(\mathbf l_1,\mathbf l_2,\mathbf l_3,\mathbf l_4, T^*),
\]
<p>再取伴随矩阵 \(Q=\operatorname{adj}(Q^*)\) 回到原平面。</p>""",
        [
            "A1 : d_xy_f_f 2 -2 # hidden",
            "A2 : d_xy_f_f 2 2 # hidden",
            "l1 : l_join_d_d A1 A2 # navy",
            "B1 : d_xy_f_f -2 -2 # hidden",
            "B2 : d_xy_f_f -2 2 # hidden",
            "l2 : l_join_d_d B1 B2 # navy",
            "C1 : d_xy_f_f -2 1.5 # hidden",
            "C2 : d_xy_f_f 2 1.5 # hidden",
            "l3 : l_join_d_d C1 C2 # navy",
            "D1 : d_xy_f_f -2 -1.5 # hidden",
            "D2 : d_xy_f_f 2 -1.5 # hidden",
            "l4 : l_join_d_d D1 D2 # navy",
            "T : d_xy_f_f 2 0 # red",
            "C : c_conic_4l_contact_l_l_l_l_d l1 l2 l3 l4 T # sun",
        ],
        notes=[
            "接口不检查 T 是否落在 l1 上；违背前提时仍按对偶公式给出某个代数圆锥曲线。",
            "四条切线中三条共点或重复时结果退化为退化曲线或零对象。",
        ],
        related=["conic-sections", "c_conic_4pt_tangent_d_d_d_d_d"],
    ),
    spec(
        "c_conic_cde_d_d_d",
        "椭圆·中心+共轭定点",
        "以中心 O 和两条共轭半直径端点 P1、P2 确定的中心椭圆。",
        r"""<p>取仿射基 \(M=[u\ v\ o]\)，其中 \(u=P_1-O,\ v=P_2-O,\ o=O\)（按齐次归一化构造）。在以 \(O\) 为原点、\(u,v\) 为基的仿射坐标 \((\xi,\eta)\) 下，过两个基向量端点的中心椭圆方程为</p>
\[
\xi^2+\eta^2=1.
\]
<p>换回齐次坐标：</p>
\[
Q=\operatorname{adj}(M)^{\mathsf T}\operatorname{diag}(1,1,-1)\operatorname{adj}(M).
\]
<p>\(P_1,P_2\) 都在结果椭圆上，且 \(OP_1,OP_2\) 是一对共轭半直径方向。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "P1 : d_xy_f_f 1.8 0 # red",
            "P2 : d_xy_f_f 0 1.2 # sky",
            "C : c_conic_cde_d_d_d O P1 P2 # navy",
        ],
        notes=[
            "若 O、P1、P2 共线或重合，变换矩阵奇异，结果退化为两条直线/二重线或零曲线。",
            "P1、P2 是共轭半直径端点而非任意两点：它们不要求正交或等长。",
        ],
        related=["conic-sections", "c_conic_cdh_d_d_d", "l_conjdiam_c_l"],
    ),
    spec(
        "c_conic_cdh_d_d_d",
        "双曲线·中心+共轭定点",
        "由中心 O、主双曲线上的半直径端点 P1 与共轭半直径端点 P2 确定双曲线。",
        r"""<p>使用同一仿射基 \(M=[u\ v\ o]\)（\(u=P_1-O,\ v=P_2-O,\ o=O\)），但二次型符号取 \((+1,-1)\)：</p>
\[
\xi^2-\eta^2=1,\qquad
Q=\operatorname{adj}(M)^{\mathsf T}\operatorname{diag}(1,-1,-1)\operatorname{adj}(M).
\]
<p>因此在基坐标中 \(P_1\) 对应 \((1,0)\)，位于主双曲线上；\(P_2\) 对应 \((0,1)\)，代入得 \(-1\)，所以它落在共轭双曲线 \(\xi^2-\eta^2=-1\) 上。等价地，\(O+i(P_2-O)\) 位于原复双曲线上。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "P1 : d_xy_f_f 1.5 0 # red",
            "P2 : d_xy_f_f 0 1 # sky",
            "C : c_conic_cdh_d_d_d O P1 P2 # navy",
        ],
        notes=[
            "重要：P2 不是结果双曲线上的点，而是共轭半直径端点（位于共轭双曲线上）；别把它当成普通曲线上一点。",
            "O、P1、P2 共线/重合时矩阵奇异，自然退化为退化曲线或零对象。",
        ],
        related=["conic-sections", "c_conic_cde_d_d_d", "c_conjhyper_c"],
    ),
    spec(
        "c_conic_fde_d_l_f",
        "圆锥曲线·焦点+准线+离心率",
        "由焦点 F、准线 l 与离心率 e 确定的圆锥曲线（e<1 椭圆，=1 抛物线，>1 双曲线）。",
        r"""<p>焦点—准线定义是“到焦点距离等于离心率乘以到准线距离”：</p>
\[
\|X-F\|=|e|\cdot d(X,l).
\]
<p>平方并把焦点嵌入点圆、准线嵌入二重直线二次型（<code>focus.as_conic()</code> 与 <code>directrix.as_conic()</code>）得到齐次闭式：</p>
\[
Q=(a^2+b^2)\,Q_{\text{focus-point}}-e^2 z_F^2\,(l\,l^{\mathsf T}),
\]
<p>其中 \(l=(a:b:c)\)。整个构造无须开方或除零，\(e\) 仅通过 \(e^2\) 进入。</p>""",
        [
            "F : d_xy_f_f 0 0.5 # red",
            "L1 : d_xy_f_f -2 -1 # hidden",
            "L2 : d_xy_f_f 2 -1 # hidden",
            "l : l_join_d_d L1 L2 # sky dashed",
            "C : c_conic_fde_d_l_f F l 0.5 # navy",
        ],
        notes=[
            "e 以实数字面量传入，只依赖 e²；负 e 与正 e 给出同一曲线。",
            "e=0 时退化为焦点处的点圆；e=1 为抛物线；e>1 为双曲线；焦点落在准线上时二次型退化。",
        ],
        related=["conic-sections", "c_parab_fd_d_l", "circular-points"],
    ),
    spec(
        "c_parab_tangent_d_d_d",
        "抛物线·两点+切线交点",
        "过 A、B 且两条切线交于 P（即 A 处切于 AP、B 处切于 BP）的唯一抛物线。",
        r"""<p>设 \(t_A=A\times P,\ t_B=B\times P,\ c=A\times B\)。所有过 A、B 且分别以 \(t_A,t_B\) 为切线的圆锥曲线组成铅笔</p>
\[
Q(\lambda)=T+\lambda U,\quad T=t_A t_B^{\mathsf T}+t_B t_A^{\mathsf T},\quad U=c\,c^{\mathsf T}.
\]
<p>抛物线条件是与无穷远直线相切，即左上 2×2 块满足 \(Q_{00}Q_{11}-Q_{01}^2=0\)。因 \(U\) 的左上块秩 1，该条件对 \(\lambda\) 线性，得到无除法解</p>
\[
N=T_{00}T_{11}-T_{01}^2,\quad
D=T_{00}U_{11}+T_{11}U_{00}-2T_{01}U_{01},\quad
Q=DT-NU.
\]
<p>输出归一化。</p>""",
        [
            "A : d_xy_f_f 2 1 # red",
            "B : d_xy_f_f -2 1 # red",
            "P : d_xy_f_f 0 -1 # sky",
            "C : c_parab_tangent_d_d_d A B P # navy",
        ],
        notes=[
            "A、B、P 共线（控制三角形退化）或 A=B 时返回零对象。",
            "两条切线 AP、BP 平行时退化为平行切线对（退化抛物线）。",
        ],
        related=["conic-sections", "c_parab_tangents_d_d_d_d", "c_parab_fd_d_l"],
    ),
    spec(
        "c_parab_tangents_d_d_d_d",
        "抛物线·两点+两切线点",
        "由两点及它们处切线上的点确定两条切线，再构造抛物线。",
        r"""<p>输入 \(A,T_A,B,T_B\)，先得到两条切线 \(t_A=A T_A,\ t_B=B T_B\)，求交点</p>
\[
P=t_A\cap t_B,
\]
<p>再调用两点 + 切线交点构造：过 A、B、分别切于 \(AP,BP\) 的抛物线。因此它是 <code>c_parab_tangent_d_d_d</code> 的便捷包装，完全共享退化结果。</p>""",
        [
            "A : d_xy_f_f 2 1 # red",
            "TA : d_xy_f_f 3 2 # forest",
            "B : d_xy_f_f -2 1 # red",
            "TB : d_xy_f_f -3 2 # ube",
            "C : c_parab_tangents_d_d_d_d A TA B TB # navy",
        ],
        notes=["两切线平行时 P 为无穷远点，构造进入“平行切线对/退化”分支；控制点共线时零对象。"],
        related=["conic-sections", "c_parab_tangent_d_d_d"],
    ),
    spec(
        "c_parab_fd_d_l",
        "抛物线·焦点+准线",
        "焦点 F 与准线 l 确定的抛物线（e=1 的焦点准线构造）。",
        r"""<p>抛物线是到焦点与到准线等距的轨迹 \(\|X-F\|=d(X,l)\)。它是焦点—准线—离心率构造在 \(e=1\) 时的特例：</p>
\[
Q=(a^2+b^2)\,Q_{\text{focus-point}}-z_F^2\,l\,l^{\mathsf T}.
\]
<p>顶点位于焦点到准线垂线段中点，轴过焦点且垂直于准线；这些性质可由二次曲线度量提取自动得到。</p>""",
        [
            "F : d_xy_f_f 0 1 # red",
            "L1 : d_xy_f_f -2 -1 # hidden",
            "L2 : d_xy_f_f 2 -1 # hidden",
            "l : l_join_d_d L1 L2 # sky dashed",
            "C : c_parab_fd_d_l F l # navy",
        ],
        notes=["F 落在 l 上时二次型退化为退化对象；这是全函数传播而不是报错。"],
        related=["conic-sections", "c_conic_fde_d_l_f", "c_parab_tangent_d_d_d"],
    ),
    spec(
        "c_ellip_fp_dd_d",
        "椭圆·骈焦点+点",
        "以骈点两分点为焦点、过给定点的椭圆。",
        r"""<p>设焦点为 \(F_1,F_2\)，曲线上一点 \(P\)。椭圆条件为到两焦点距离之和为常数：</p>
\[
2a=d_1+d_2,\qquad d_i=\|P-F_i\|.
\]
<p>内核用共焦对偶铅笔重建二次曲线：</p>
\[
Q^*(\lambda)=-\tfrac12(F_1F_2^{\mathsf T}+F_2F_1^{\mathsf T})+\lambda z_1z_2 C_\infty^*,\qquad
\lambda=\tfrac14\bigl((d_1+d_2)^2-d_{12}^2\bigr),
\]
<p>其中 \(C_\infty^*=\operatorname{diag}(1,1,0)\)，最后取 \(Q=\operatorname{adj}(Q^*)\)。对复焦点与复点同样成立。</p>""",
        [
            "F1 : d_xy_f_f -1.5 0 # red",
            "F2 : d_xy_f_f 1.5 0 # red",
            "FF : dd_pair_d_d F1 F2 # hidden",
            "P : d_xy_f_f 0 2 # sky",
            "C : c_ellip_fp_dd_d FF P # navy",
        ],
        notes=[
            "P 落在两焦点连线上且不在允许位置时，椭圆退化为线段/退化二次曲线或零对象。",
            "焦点对可以是共轭复点（由虚对象构造得到），仍返回椭圆；两焦点重合时退化为圆。",
            "等价变体 <code>c_ellip_fp_d_dd</code> 实参顺序为“点、骈焦点”。",
        ],
        related=["conic-sections", "du-dot", "c_hyper_fp_dd_d", "c_ellip_f2p_d_d_d"],
    ),
    spec(
        "c_hyper_fp_dd_d",
        "双曲线·骈焦点+点",
        "以骈点两分点为焦点、过给定点的双曲线。",
        r"""<p>与椭圆共用共焦对偶铅笔，但取距离之差：</p>
\[
2a=|d_1-d_2|,\qquad
\lambda=\tfrac14\bigl((d_1-d_2)^2-d_{12}^2\bigr),
\]
\[
Q^*(\lambda)=-\tfrac12(F_1F_2^{\mathsf T}+F_2F_1^{\mathsf T})+\lambda z_1z_2 C_\infty^*,\qquad
Q=\operatorname{adj}(Q^*).
\]
<p>复距离用主值平方根；构造对两焦点对称，支持复焦点与复点。</p>""",
        [
            "F1 : d_xy_f_f -1.5 0 # red",
            "F2 : d_xy_f_f 1.5 0 # red",
            "FF : dd_pair_d_d F1 F2 # hidden",
            "P : d_xy_f_f 1.5 1.25 # sky",
            "C : c_hyper_fp_dd_d FF P # navy",
        ],
        notes=[
            "P 到两焦点距离之差必须非零（P 不落在线段中垂线上）才能得到非退化双曲线；退化时由公式自然产生退化对象。",
            "同一焦点对与点 P 唯一确定实分支过 P 的那条双曲线；等价变体 <code>c_hyper_fp_d_dd</code> 实参顺序相反。",
        ],
        related=["conic-sections", "du-dot", "c_ellip_fp_dd_d", "c_hyper_f2p_d_d_d"],
    ),
    spec(
        "c_ellip_f2p_d_d_d",
        "椭圆·两焦点+点",
        "两个独立点作焦点、过一点的椭圆，是骈焦点版本的参数展开口令。",
        r"""<p>内部先构造骈点 \(\{F_1,F_2\}\)，再走椭圆骈焦点 + 点构造：</p>
\[
\lambda=\tfrac14\bigl((\|P-F_1\|+\|P-F_2\|)^2-\|F_1-F_2\|^2\bigr),
\]
<p>由共焦对偶铅笔取伴随得到椭圆。</p>""",
        [
            "F1 : d_xy_f_f -1.5 0 # red",
            "F2 : d_xy_f_f 1.5 0 # red",
            "P : d_xy_f_f 0 2 # sky",
            "C : c_ellip_f2p_d_d_d F1 F2 P # navy",
        ],
        notes=["焦点顺序无关；两焦点重合时退化为圆。P 在两焦点连线上的退化位置可能导致退化曲线。"],
        related=["conic-sections", "c_ellip_fp_dd_d", "c_hyper_f2p_d_d_d"],
    ),
    spec(
        "c_hyper_f2p_d_d_d",
        "双曲线·两焦点+点",
        "两个独立点作焦点、过给定点的双曲线。",
        r"""<p>先组成焦点骈点 \(\{F_1,F_2\}\)，再取距离差构造：</p>
\[
\lambda=\tfrac14\bigl((\|P-F_1\|-\|P-F_2\|)^2-\|F_1-F_2\|^2\bigr),
\]
<p>用同一共焦对偶铅笔 \(Q^*\) 的伴随矩阵 \(Q=\operatorname{adj}(Q^*)\) 得到双曲线。</p>""",
        [
            "F1 : d_xy_f_f -1.5 0 # red",
            "F2 : d_xy_f_f 1.5 0 # red",
            "P : d_xy_f_f 1.5 1.25 # sky",
            "C : c_hyper_f2p_d_d_d F1 F2 P # navy",
        ],
        notes=["焦点顺序无关；P 在两焦点中垂线上会退化为退化对象。"],
        related=["conic-sections", "c_hyper_fp_dd_d", "c_ellip_f2p_d_d_d"],
    ),
    spec(
        "c_hyper_ad_x_d",
        "双曲线·渐近线+点",
        "以叉线两条成员直线为渐近线、过给定点的圆锥曲线（实交叉线给双曲线）。",
        r"""<p>设渐近线为叉线 \(X=\{l,m\}\)，其退化二次型 \(Q_{\text{asy}}=\tfrac12(lm^{\mathsf T}+ml^{\mathsf T})\)。所有以 \(l\cup m\) 为渐近线的圆锥曲线在由 \(Q_{\text{asy}}\) 与二重无穷远直线 \(L_\infty^2\) 张成的铅笔中，代入点 \(P\)：</p>
\[
Q=P_z^2\,Q_{\text{asy}}-(P^{\mathsf T}Q_{\text{asy}}P)\,L_\infty^2.
\]
<p>实数交叉直线给出双曲线；共轭复交叉直线给出椭圆；一般复交叉直线给出复圆锥曲线。</p>""",
        [
            "A1 : d_xy_f_f -2 -2 # hidden",
            "A2 : d_xy_f_f 2 2 # hidden",
            "l1 : l_join_d_d A1 A2 # navy",
            "B1 : d_xy_f_f -2 2 # hidden",
            "B2 : d_xy_f_f 2 -2 # hidden",
            "l2 : l_join_d_d B1 B2 # forest",
            "X : x_pair_l_l l1 l2 # hidden",
            "P : d_xy_f_f 2 1 # red",
            "C : c_hyper_ad_x_d X P # sun",
        ],
        notes=[
            r"点 P 落在渐近线上（\(P^{\mathsf T}Q_{\text{asy}}P=0\)）时退化；两条渐近线重合时也退化。",
            "等价变体 <code>c_hyper_ad_d_x</code> 实参顺序为“点、叉线”。",
        ],
        related=["conic-sections", "cross-line", "c_hyper_fp_dd_d"],
    ),
    spec(
        "c_dual_c",
        "对偶圆锥曲线",
        "圆锥曲线矩阵的伴随矩阵，描述切线族的对偶二次曲线。",
        r"""<p>原曲线 \(Q\) 上点的极线构成对偶平面中的二次曲线，其矩阵为</p>
\[
Q^*=\operatorname{adj}(Q)
\]
<p>（非退化时等价于 \(Q^{-1}\) 乘行列式）。直线 \(\mathbf l\) 是原曲线切线的条件为 \(\mathbf l^{\mathsf T}Q^*\mathbf l=0\)。点—线对偶把“过点的曲线”变成“切于线的包络”；退化时伴随矩阵可能降秩。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "Cd : c_dual_c C # sun",
        ],
        notes=[
            "零曲线/奇异曲线经伴随矩阵可能变为零、直线或点；对偶只是同一线性代数在不同空间中的读法。",
        ],
        related=["conic-sections", "l_polar_d_c", "d_polar_l_c"],
    ),
    spec(
        "c_conj_c",
        "共轭圆锥曲线",
        "逐系数取复共轭，实圆锥曲线固定，复曲线与其共轭成对。",
        r"""<p>二次型矩阵逐元素共轭：</p>
\[
\overline Q=(\bar Q_{ij}).
\]
<p>曲线 \(Q\) 的复共轭曲线 \(\overline Q\) 与点共轭、线共轭相容；实系数圆锥曲线在射影意义下固定。它把虚圆点、共轭虚焦点对、共轭虚交点等结构成对对应。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "Cc : c_conj_c C # sun",
        ],
        notes=["实圆锥曲线作为射影曲线固定；演示中两条曲线重合，用于说明实几何在共轭下不变。"],
        related=["conic-sections", "d_conj_d", "l_conj_l", "circular-points"],
    ),
    spec(
        "c_symm_c_d",
        "曲线关于点对称",
        "圆锥曲线在中心对称下的像，用伴随矩阵变换二次型。",
        r"""<p>中心对称矩阵 \(H_C\) 满足点 \(\mathbf p'=H_C\mathbf p\)。二次型曲线按逆置相似变换：</p>
\[
Q' = H_C^{-\mathsf T}QH_C^{-1}\propto \operatorname{adj}(H_C)^{\mathsf T}Q\operatorname{adj}(H_C).
\]
<p>用伴随矩阵避免真逆；中心在无穷远或矩阵奇异时自然得到零/退化曲线，不做回退。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 1.6 0 # hidden",
            "V : d_xy_f_f 0 1.2 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "S : d_xy_f_f 1 0.5 # red",
            "C2 : c_symm_c_d C S # sun",
        ],
        notes=["对称中心在无穷远时结果为像为零/退化对象。"],
        related=["conic-sections", "d_symm_d_d", "l_symm_l_d", "c_symm_c_l"],
    ),
    spec(
        "c_symm_c_l",
        "曲线关于直线对称",
        "圆锥曲线关于直线的镜像，复用反射矩阵的伴随变换。",
        r"""<p>轴直线 \(l\) 定义反射矩阵 \(H_l\)。曲线坐标变换为</p>
\[
Q' \propto \operatorname{adj}(H_l)^{\mathsf T}Q\operatorname{adj}(H_l).
\]
<p>与点/直线反射共享同一矩阵，保持复系数代数全函数；轴为无穷远直线时伴随矩阵为零，曲线变为零对象。</p>""",
        [
            "O : d_xy_f_f -1.2 0 # hidden",
            "U : d_xy_f_f -0.2 0 # hidden",
            "V : d_xy_f_f -1.2 0.8 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "S1 : d_xy_f_f 0 -2 # hidden",
            "S2 : d_xy_f_f 0 2 # hidden",
            "axis : l_join_d_d S1 S2 # sky dashed",
            "C2 : c_symm_c_l C axis # sun",
        ],
        notes=["反射轴退化（无穷远/零直线）时输出零曲线；原曲线为退化曲线时同样按矩阵传播。"],
        related=["conic-sections", "d_symm_d_l", "l_symm_l_l", "c_symm_c_d"],
    ),
    spec(
        "c_conjhyper_c",
        "共轭双曲线",
        "与给定中心二次曲线共渐近线、互换主轴方向的双曲线。",
        r"""<p>设中心为 \(O=Q^*\mathbf l_\infty\)。与 \(Q\) 共渐近线且共轭的曲线由翻转载荷得到：</p>
\[
Q_{\text{conj}}=O_z^2\,Q-2\,(O^{\mathsf T}QO)\,L_\infty^2.
\]
<p>对标准双曲线 \(x^2/a^2-y^2/b^2=1\)，结果变为 \(y^2/b^2-x^2/a^2=1\)，两支沿虚轴方向；若原曲线是椭圆，结果变成虚椭圆（无实轨迹）。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 1.5 0 # hidden",
            "V : d_xy_f_f 0 0.8 # hidden",
            "C : c_conic_cdh_d_d_d O U V # navy",
            "Cc : c_conjhyper_c C # sun",
        ],
        notes=[
            "曲线中心在无穷远（抛物线）或零/退化时，公式仍给出代数结果，但未必是经典共轭双曲线。",
            "椭圆经此操作得到无实轨迹的虚圆锥曲线，绘制时被跳过。",
        ],
        related=["conic-sections", "c_conic_cdh_d_d_d", "l_conjdiam_c_l"],
    ),
    spec(
        "c_quad_f_f_f_f_f_f",
        "六系数圆锥曲线",
        "直接用六个实系数 (A,B,C,D,E,F) 给出对称矩阵二次型。",
        r"""<p>参数顺序为 \((A,B,C,D,E,F)\)，对应</p>
\[
Q=\begin{pmatrix}
A&B&D\\
B&C&E\\
D&E&F
\end{pmatrix},
\qquad
A x^2+2Bxy+C y^2+2Dxz+2Eyz+F z^2=0 .
\]
<p>注意交叉项 \(xy,xz,yz\) 的系数在方程中分别是 \(2B,2D,2E\)；若想用传统系数 \(B'xy\) 请传 \(B=B'/2\)。</p>""",
        [
            "C : c_quad_f_f_f_f_f_f 1 0 1 0 0 -1 # navy",
        ],
        notes=[
            "六系数全为零时为零曲线；任意实系数都合法输入，可表示椭圆、双曲线、抛物线、退化线对、点圆或空集（如 x²+y²+1=0 无实点）。",
            "交叉项注意 2 倍因子。",
        ],
        related=["conic-sections", "c_asconic_d", "c_asconic_l", "c_asconic_x"],
    ),
    spec(
        "c_asconic_d",
        "点圆",
        "以点为圆心的半径 0 退化圆锥曲线（两条迷向直线）。",
        r"""<p>点圆方程要求只有在 \(X=O\) 时为零且为圆，齐次形式为</p>
\[
(x z_0-x_0 z)^2+(y z_0-y_0 z)^2=0,
\]
<p>矩阵秩为 2，其唯一实轨迹是点 \(O\)；它对应两条过 \(O\) 的迷向复直线 \(x-x_0=\pm i(y-y_0)\)，全部经过 \(I,J\)。</p>""",
        [
            "P : d_xy_f_f 1 0.5 # red",
            "C : c_asconic_d P # sun",
        ],
        notes=[
            "点圆是秩 2 退化曲线，不是零对象；<code>d_asdot_c</code> 可提取其奇异点 P。",
            "在实平面绘制中可能只表现为一个孤立点/不绘制，取决于退化曲线绘制处理。",
        ],
        related=["conic-sections", "d_asdot_c", "c_asconic_l"],
    ),
    spec(
        "c_asconic_l",
        "直线二次型",
        "直线的二重线二次型 Q = l lᵀ（方程 l(x)²=0）。",
        r"""<p>把直线 \(\mathbf l=(a:b:c)\) 嵌入对称矩阵：</p>
\[
Q=\mathbf l\,\mathbf l^{\mathsf T},\qquad \text{方程 }(ax+by+cz)^2=0.
\]
<p>这是秩 1 退化圆锥曲线，几何上可视为二重直线；<code>l_asline_c</code> 可从矩阵提取原直线。</p>""",
        [
            "A : d_xy_f_f -2 -1 # hidden",
            "B : d_xy_f_f 2 1 # hidden",
            "l : l_join_d_d A B # navy",
            "C : c_asconic_l l # sun",
        ],
        notes=[
            r"它与广义圆空间中的直线 <code>line_as_generalized_circle</code>（\(l\cup l_\infty\)）不同：这里没有无穷远直线因子。",
            "零直线给出零矩阵。",
        ],
        related=["conic-sections", "l_asline_c", "c_asconic_x"],
    ),
    spec(
        "c_asconic_x",
        "叉线退化二次曲线",
        "两条直线的并：Q = ½(l mᵀ + m lᵀ)，方程 l(x)m(x)=0。",
        r"""<p>对叉线 \(X=\{l,m\}\) 构造对称矩阵</p>
\[
Q=\tfrac12(\mathbf l\,\mathbf m^{\mathsf T}+\mathbf m\,\mathbf l^{\mathsf T}),
\]
<p>其二次方程为 \(l(\mathbf x)\,m(\mathbf x)=0\)，恰好是两条成员直线的并。两直线不重合时矩阵秩为 2；公共交点是唯一奇异点。</p>""",
        [
            "A1 : d_xy_f_f -2 -2 # hidden",
            "A2 : d_xy_f_f 2 2 # hidden",
            "l1 : l_join_d_d A1 A2 # navy",
            "B1 : d_xy_f_f -2 2 # hidden",
            "B2 : d_xy_f_f 2 -2 # hidden",
            "l2 : l_join_d_d B1 B2 # forest",
            "X : x_pair_l_l l1 l2 # hidden",
            "C : c_asconic_x X # sun",
        ],
        notes=[
            "平行直线对的交叉点在无穷远，仍是合法秩 2 退化曲线（其奇异点在无穷远）。",
            "两成员直线重合时退化为秩 1 二重直线。",
        ],
        related=["conic-sections", "cross-line", "x_asxline_c"],
    ),
    spec(
        "c_invert_c_c",
        "反演曲线",
        "广义圆（圆/广义直线）关于圆的反演，闭式多项式变换。",
        r"""<p>把目标广义圆写成 \(Q=A(x^2+y^2)+2Dxz+2Eyz+Fz^2\)，反演基圆写成同型系数 \((A_0,D_0,E_0,F_0)\)。令 \(s_0=D_0^2+E_0^2,\ k_0=s_0-A_0F_0,\ t=D_0D+E_0E\)，反演像系数为</p>
\[
\begin{aligned}
A'&=s_0A-2A_0t+A_0^2F,\\
D'&=F_0D_0A+(k_0-2D_0^2)D-2D_0E_0E+A_0D_0F,\\
E'&=F_0E_0A-2D_0E_0D+(k_0-2E_0^2)E+A_0E_0F,\\
F'&=F_0^2A-2F_0t+s_0F .
\end{aligned}
\]
<p>全程齐次多项式、零除法、零分支。典型情形：过反演中心的圆变为广义直线；不过中心的圆仍为圆；反演基退化为直线时变为关于该直线的镜像。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "Inv : c_circle_cr_d_f O 1.5 # sky",
            "C0 : d_xy_f_f 1 0 # hidden",
            "P0 : d_xy_f_f 1.4 0 # hidden",
            "C : c_circle_cp_d_d C0 P0 # navy",
            "C2 : c_invert_c_c C Inv # sun",
        ],
        notes=[
            r"数学前提：目标曲线与反演基都属于广义圆空间（\(A=C,\ B=0\)）。接口不校验；对一般椭圆等只是对系数做上述多项式延拓，不保形。",
            r"过反演中心 \(A_0\) 的圆反演后 \(A'=0\)，落入广义直线类（直线 ∪ 无穷远直线）；可用 <code>generalized_circle_as_line</code> 提取仿射直线。",
        ],
        related=["c_invert_l_c", "d_invert_d_c", "c_circle_cr_d_f"],
    ),
    spec(
        "c_circumcircle_td",
        "汆点外接圆",
        "过汆点三个顶点的圆，由五点定曲线过 A,B,C,I,J 构造。",
        r"""<p>三角形外接圆是过三顶点与两个虚圆点 \(I=(1:i:0),J=(1:-i:0)\) 的圆锥曲线：</p>
\[
Q=\operatorname{conic5p}(A,B,C,I,J).
\]
<p>任何过 \(I,J\) 的圆锥曲线都是圆（或广义直线）；因此无需先求圆心再定半径，也无需区分坐标轴旋转。三点共线时五点构造退化为「直线 \(ABC\) ∪ 无穷远直线」。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C1 : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C1 # hidden",
            "Circ : c_circumcircle_td T # navy",
        ],
        notes=[
            r"三点共线时得到广义直线 \(ABC\cup l_\infty\)，仍过 I,J；存在重合点时为零曲线。",
            "复三角形沿用同一构造，圆可能为虚圆/点圆。",
        ],
        related=["tri-dot", "circular-points", "c_circle_3d_d_d_d", "d_circumcenter_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "c_incircle_td",
        "汆点内切圆",
        "三角形内心为圆心、到任一边的垂足为圆上点的内切圆。",
        r"""<p>先由带长重心坐标求内心</p>
\[
I=\frac{aP+bQ+cR}{a+b+c},
\]
<p>再取 \(I\) 到边 \(QR\) 的垂足 \(F\)，构造圆 <code>circle_from_center_point(I,F)</code>。由于 \(I\) 是内心，\(F\) 到三边距离相等，因此该圆与三边都相切；不显式取半径避免了额外的开方。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C1 : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C1 # hidden",
            "CI : c_incircle_td T # sun",
        ],
        notes=[
            "实三角形给出标准内切圆；复三角形沿用主值边长分支，可能对应内/旁切圆之一。",
            "退化三角形（共线/重合点）时内心或垂足退化，圆可能退化为广义直线/零对象。",
        ],
        related=["tri-dot", "d_incenter_td", "td_intouch_td", "c_circle_3l_l_l_l"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "c_ninepoint_td",
        "汆点九点圆",
        "三角形三边中点汆点的外接圆（也过三垂足与顶点到垂心中点）。",
        r"""<p>九点圆是三条边中点组成的中点三角形 \(T_{\text{med}}\) 的外接圆：</p>
\[
N_{\text{circle}}=\operatorname{circumcircle}(T_{\text{med}}).
\]
<p>它也经过三个垂足，以及顶点与垂心连线的三个中点，共九点；圆心是外心与垂心中点，半径是外接圆半径的一半。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C1 : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C1 # hidden",
            "NP : c_ninepoint_td T # sun",
        ],
        notes=[
            "三角形退化（共线）时中点三角形仍共线，得到广义直线而非普通圆；重合点导致零曲线。",
        ],
        related=["tri-dot", "td_medial_td", "d_ninecenter_td", "l_euler_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "c_c_c_tc",
        "汆圆解构三圆",
        "按存储顺序拆出汆圆的三个成员圆锥曲线。",
        r"""<p>汆圆 \(TC=\{C_1,C_2,C_3\}\) 几何上无序，内部按构造输入顺序存储。本方法返回三个成员圆锥曲线 \((C_1,C_2,C_3)\)，与三个输出名依次对应。</p>""",
        [
            "O1 : d_xy_f_f -1 0 # hidden",
            "O2 : d_xy_f_f 1.1 0.4 # hidden",
            "O3 : d_xy_f_f 0.1 -1 # hidden",
            "C1 : c_circle_cr_d_f O1 1.2 # hidden",
            "C2 : c_circle_cr_d_f O2 1.3 # hidden",
            "C3 : c_circle_cr_d_f O3 1.4 # hidden",
            "TC : tc_c_c_c C1 C2 C3 # hidden",
            "K1 K2 K3 : c_c_c_tc TC # sun",
        ],
        notes=[
            "输出顺序等于构造实参顺序；几何汆圆本身对三成员排列不敏感。",
            "成员可以是任意圆锥曲线（<code>tc_c_c_c</code> 不校验是否为圆）。",
        ],
        related=["tri-circle", "tc_c_c_c", "td_centers_tc"],
    ),
    spec(
        "c_invert_l_c",
        "直线关于圆反演",
        "直线关于圆的反演像：一般得到过圆心的圆，过圆心时得到广义直线。",
        r"""<p>先把直线 \(l\) 嵌入广义圆空间（\(A=0\)，表示 \(l\cup l_\infty\)），再调用广义圆反演公式。若直线到反演圆心距离为 \(d\ne0\)，反演像是过反演圆心、圆心在垂线上、半径 \(R^2/(2d)\) 的圆；若直线过反演圆心（\(d=0\)），像退化为它自身所在的广义直线类（\(A'=0\)）。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "Inv : c_circle_cr_d_f O 1.5 # sky",
            "L1 : d_xy_f_f 1 -2 # hidden",
            "L2 : d_xy_f_f 1 2 # hidden",
            "l : l_join_d_d L1 L2 # red",
            "C : c_invert_l_c l Inv # sun",
        ],
        notes=[
            "反演基必须是圆或广义圆（按圆的系数公式处理）；接口不校验。",
            "返回类型始终是 <code>Conic</code>：过反演中心的直线对应广义直线类（直线 ∪ 无穷远直线），需要直线时用圆桥接方法提取。",
        ],
        related=["c_invert_c_c", "d_invert_d_c", "c_circle_cr_d_f"],
    ),
]
