from .common import spec

SPECS = [
    spec(
        "d_xy_f_f",
        "自由点",
        "由两个实数字面量构造仿射点 (x:y:1)。",
        r"""<p>方法把平面上的实数坐标 \((x,y)\) 嵌入复射影平面：</p>
\[
(x,y)\longmapsto \mathbf p=(x:y:1).
\]
<p>自由点是仅有的两个“纯数值”基本对象之一（另一个是六系数圆锥曲线），也是所有拖拽交互的起点。输出坐标不再归一化，点到无穷远时 \(z=0\)。</p>""",
        [
            "A : d_xy_f_f -1.5 0.8 # red",
            "B : d_xy_f_f 2 -0.5 # sky",
        ],
        notes=[
            "只接受两个实数字面量，不接受对象引用；在界面中自由点默认可拖动。",
            "坐标是实数；虚点由曲线求交等复代数构造产生，不能直接用此方法输入。",
        ],
        related=["l_join_d_d"],
    ),
    spec(
        "d_meet_l_l",
        "两线交点",
        "两直线叉积得到射影交点，平行线自然交于无穷远点。",
        r"""<p>在齐次坐标下，直线 \(\mathbf l=(a:b:c)\) 与 \(\mathbf m=(a':b':c')\) 的交点为</p>
\[
\mathbf p=\mathbf l\times\mathbf m.
\]
<p>这自动覆盖所有情形：不平行时得到有限交点；平行时 \(z=0\)，得到同一方向无穷远点；两线重合时叉积为零向量 \((0:0:0)\)，即零对象。</p>""",
        [
            "A : d_xy_f_f -2 -1 # red",
            "B : d_xy_f_f 2 1 # red",
            "C : d_xy_f_f -2 1 # sky",
            "D : d_xy_f_f 2 -1 # sky",
            "l : l_join_d_d A B # navy",
            "m : l_join_d_d C D # forest",
            "P : d_meet_l_l l m # sun",
        ],
        notes=[
            "两线平行时输出无穷远点：它仍是合法、可继续参与构造的点，只是默认仿射视图不绘制。",
            "两线重合（同一直线）时叉积为零点，输出零对象。",
        ],
        related=["l_join_d_d", "d_inf_l"],
    ),
    spec(
        "d_mid_d_d",
        "中点",
        "两点的仿射中点，用齐次坐标多项式消去代表元缩放。",
        r"""<p>设 \(P=(X_1:Y_1:Z_1)\)、\(Q=(X_2:Y_2:Z_2)\)，中点为</p>
\[
M=\left(X_1Z_2+X_2Z_1:\;Y_1Z_2+Y_2Z_1:\;2Z_1Z_2\right).
\]
<p>它只使用无穷远直线 \(z=0\) 定义，不使用虚圆点或角度长度，因此在仿射坐标中就是 \((P+Q)/2\)，且与两点代表性缩放无关。</p>""",
        [
            "A : d_xy_f_f -2 0 # red",
            "B : d_xy_f_f 2 1 # sky",
            "M : d_mid_d_d A B # sun",
        ],
        notes=[
            "中点是仿射概念而非射影不变量：射影变换后一般不再是中点（除非保持无穷远直线）。",
            r"某点为无穷远点（\(Z=0\)）或两点位于无穷远时，公式自然退化到无穷远或零对象。",
        ],
        related=["d_center_dd", "d_symm_d_d"],
    ),
    spec(
        "d_param_c_f",
        "曲线上参数点",
        "按圆锥曲线自身的典范参数化取曲线上的点。",
        r"""<p>对非退化圆锥曲线 \(Q\)，内核先求一组满足 \(Q=\text{对称化}(v_0s^2+v_1st+v_2t^2)\) 的 Veronese 标架，再用齐次参数 \((s:t)\in\mathbb{CP}^1\) 取点：</p>
\[
P(t)=v_0+v_1t+v_2t^2\quad(t=(1:t)),\qquad P(\infty)=v_2.
\]
<p>退化情形分别处理：两条相异直线用分段有理参数覆盖两支；二重直线使用线性参数化。实参数 \(t\) 先按是否 \(|t|\le 1\) 选择 \((1:t)\) 或 \((1/t:1)\)，避免数值上溢。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "P : d_param_c_f C 0.7 # sun",
        ],
        notes=[
            r"参数 \(t\) 绑定的是内核从当前二次型导出的典范标架，不是某个构造基点；同一几何点在不同位置/旋转下对应的 \(t\) 会变化，拖动时输出点可能跳变。",
            r"无效/零曲线或 NaN 参数返回零点；\(t=\pm\infty\) 表示无穷远参数点。",
        ],
        related=["d_onl_l_f", "conic-sections"],
    ),
    spec(
        "d_onl_l_f",
        "直线上参数点",
        "按直线方程的垂足基点与方向无穷远点取射影线性参数点。",
        r"""<p>对直线 \(l:ax+by+cz=0\)，直线模块选取原点到直线的垂足作为基点、方向无穷远点 \(D=(b:-a:0)\) 作为方向，定义</p>
\[
P(t)=\bigl(-ac+tb:\;-bc-ta:\;a^2+b^2\bigr).
\]
<p>在仿射坐标中这是垂足加上 \(t\) 倍单位化方向，\(t=\pm\infty\) 时精确返回方向无穷远点。由于直线只存方程，基点不是“由两点构造时传入的第一个点”，而是坐标系中的垂足。</p>""",
        [
            "A : d_xy_f_f -2 -1 # red",
            "B : d_xy_f_f 2 1 # sky",
            "l : l_join_d_d A B # navy",
            "P : d_onl_l_f l 1 # sun",
        ],
        notes=[
            r"基点固定为原点垂足而非构造起点；拖动定义直线的点时，固定参数 \(t\) 对应的点相对原两点没有稳定对应。",
            r"无穷远直线（\(a=b=0\)）没有方向无穷远点，输出零方向点。",
        ],
        related=["d_param_c_f", "line-foundation"],
    ),
    spec(
        "d_inf_l",
        "直线无穷远点",
        "取直线方向对应的无穷远点 (b:-a:0)。",
        r"""<p>直线 \(\mathbf l=(a:b:c)\) 的法向量是 \((a,b)\)，方向向量是 \((-b,a)\) 或等价地 \((b,-a)\)，其无穷远点为</p>
\[
P_\infty(l)=(b:-a:0).
\]
<p>它满足 \(l\cdot P_\infty=ab+(-a)b=0\)，因此位于该直线与无穷远直线 \(z=0\) 的交点处。平行直线共享同一个无穷远点，这是“平行线相交于无穷远”的代数表达。</p>""",
        [
            "A : d_xy_f_f -2 -1 # red",
            "B : d_xy_f_f 2 1 # sky",
            "l : l_join_d_d A B # navy",
            "D : d_inf_l l # sun",
        ],
        notes=[
            "无穷远点在默认仿射视图中不绘制，可切换到射影透视/压缩视图观察；它仍可被引用和计算。",
            r"零直线的 \(a=b=0\)，输出零向量点。",
        ],
        related=["d_meet_l_l", "d_onl_l_f"],
    ),
    spec(
        "d_center_c",
        "曲线中心",
        "求圆锥曲线的中心（无穷远直线关于曲线的极点）。",
        r"""<p>中心是无穷远直线 \(\mathbf l_\infty=(0:0:1)\) 关于圆锥曲线 \(Q\) 的极点：</p>
\[
O\propto Q^{-1}\mathbf l_\infty\propto \operatorname{adj}(Q)\mathbf l_\infty .
\]
<p>对椭圆、双曲线和圆得到有限仿射中心；对抛物线，中心落在无穷远处，正好是轴方向的无穷远点（也是抛物线与无穷远直线的切点）。用伴随矩阵避免除零，退化曲线自然给出零/退化结果。</p>""",
        [
            "A : d_xy_f_f -1.5 -1 # red",
            "B : d_xy_f_f 0 1.5 # red",
            "C1 : d_xy_f_f 1.5 -1 # red",
            "D : d_xy_f_f 2 1 # sky",
            "E : d_xy_f_f -1 2 # sky",
            "C : c_conic5d_d_d_d_d_d A B C1 D E # navy",
            "O : d_center_c C # sun",
        ],
        notes=[
            "抛物线没有有限中心，输出轴方向的无穷远点，这是合法点而非零对象。",
            "退化圆锥曲线的“中心”可能落在奇异点、整条线或零对象上，取决于矩阵秩与伴随矩阵。",
        ],
        related=["conic-sections", "d_polar_l_c"],
    ),
    spec(
        "d_center_dd",
        "骈点中点",
        "骈点两个分点的仿射中点，也用于直线∩垂线等构造。",
        r"""<p>对骈点 \(D=\{P,Q\}\)，中心是两分点的仿射中点：</p>
\[
C(D)=\frac{P+Q}{2},
\]
<p>实现为 <code>Ddot::center() → p.mid(q)</code>，与点中点使用同一套齐次多项式，因此与两分点尺度及次序无关。</p>""",
        [
            "A : d_xy_f_f -1.5 -0.5 # red",
            "B : d_xy_f_f 2 1 # sky",
            "DD : dd_pair_d_d A B # hidden",
            "M : d_center_dd DD # sun",
        ],
        notes=[
            "“中心”在这里是仿射中点（依赖无穷远直线），不是一般射影变换下的不变量。",
            "两分点重合或位于无穷远时按中点齐次公式自然退化。",
        ],
        related=["d_mid_d_d", "du-dot", "dd_mid_d_dd"],
    ),
    spec(
        "d_center_x",
        "叉线中心",
        "叉线两条成员直线的交点（自交点）。",
        r"""<p>对叉线 \(X=\{l,m\}\)，中心是成员直线交点</p>
\[
C(X)=l\times m.
\]
<p>叉线的成员无序，交换 \(l,m\) 只会让交点相差非零比例，射影意义下是同一点。两成员直线平行时中心为方向无穷远点；成员重合时为零点。</p>""",
        [
            "A : d_xy_f_f -2 -1 # red",
            "B : d_xy_f_f 2 1 # red",
            "C : d_xy_f_f -2 1 # sky",
            "D : d_xy_f_f 2 -1 # sky",
            "l : l_join_d_d A B # navy",
            "m : l_join_d_d C D # forest",
            "X : x_pair_l_l l m # hidden",
            "O : d_center_x X # sun",
        ],
        notes=[
            "成员直线平行时输出无穷远点；成员直线重合时输出零点。",
        ],
        related=["cross-line", "d_meet_l_l", "x_pair_l_l"],
    ),
    spec(
        "d_center_qd",
        "合点心点",
        "合点两骈点的自连线交点，依赖合点的配对约定。",
        r"""<p>合点 \(Q=\{\{p,q\},\{m,n\}\}\) 按存储约定分成两个骈点；两骈点各自连线为</p>
\[
l_1=p\times q,\qquad l_2=m\times n,
\]
<p>心点是这两条对顶点连线的交点</p>
\[
C(Q)=l_1\times l_2.
\]
<p>对四点完全四点形，四种点配对会产生三个对角点之一；因此心点取决于合点的初始配对约定，而不是四点集合的无序函数。</p>""",
        [
            "A : d_xy_f_f -2 -1 # red",
            "B : d_xy_f_f 2 1 # red",
            "C : d_xy_f_f -2 1 # sky",
            "D : d_xy_f_f 2 -1 # sky",
            "l1 : l_join_d_d A B # navy",
            "l2 : l_join_d_d C D # forest",
            "Q : qd_d4_d_d_d_d A B C D # hidden",
            "O : d_center_qd Q # sun",
        ],
        notes=[
            r"心点依赖配对：<code>qd_d4_d_d_d_d(A,B,C,D)</code> 取 \(\{A,B\}\) 与 \(\{C,D\}\)；换成 \(\{A,C\},\{B,D\}\) 通常得到另一个对角点。",
            "两对顶点连线平行时输出无穷远点，退化/重合时为零点。",
        ],
        related=["qu-dot", "qd_d4_d_d_d_d", "dd_deriv_qd"],
    ),
    spec(
        "d_radcenter_c_c_c",
        "三圆根心",
        "三个圆的等幂点：两两根轴的交点。",
        r"""<p>圆 \(Q_i\) 的圆幂正比于 \(\mathbf p^{\mathsf T}Q_i\mathbf p\)。令两两等幂条件相减，得到线性根轴；三圆根心是两条根轴的交点：</p>
\[
R = \operatorname{axis}(C_1,C_2)\times \operatorname{axis}(C_1,C_3).
\]
<p>实现对圆矩阵先归一化，再用齐次线性组合消去 \(x^2+y^2\) 项得到根轴；一般实圆给出唯一有限根心。若三圆同心，根轴都退化为无穷远直线，交点为无穷远/零对象。</p>""",
        [
            "O1 : d_xy_f_f -1 0 # hidden",
            "O2 : d_xy_f_f 1.1 0.4 # hidden",
            "O3 : d_xy_f_f 0.1 -1 # hidden",
            "C1 : c_circle_cr_d_f O1 1.2 # navy",
            "C2 : c_circle_cr_d_f O2 1.3 # forest",
            "C3 : c_circle_cr_d_f O3 1.4 # ube",
            "R : d_radcenter_c_c_c C1 C2 C3 # sun",
        ],
        notes=[
            r"公式按圆的系数空间（\(A=C,\ B=0\) 的广义圆）推导，接口不检查成员是否为圆；非圆一般曲线只是代数延拓，不具备根心几何意义。",
            "三圆两两同心或退化时根轴可能为无穷远直线或零直线，交点随之退化。",
        ],
        related=["l_radaxis_c_c", "tri-circle", "d_radcenter_tc"],
    ),
    spec(
        "d_asdot_c",
        "退化曲线奇异点",
        "从秩 2 退化圆锥曲线提取唯一奇异点（点圆/两直线交点）。",
        r"""<p>若退化圆锥曲线 \(Q\) 秩为 2，则其伴随矩阵秩为 1，且可写为</p>
\[
\operatorname{adj}(Q)\propto \mathbf p\,\mathbf p^{\mathsf T},
\]
<p>其中 \(\mathbf p\) 是 \(Q\) 的核向量（\(Q\mathbf p=0\)），即点圆的圆心或两条退化直线的交点。实现取伴随矩阵模长最大的列并归一化，得到 \(\mathbf p\)。</p>""",
        [
            "A : d_xy_f_f 1 0.5 # red",
            "C : c_asconic_d A # hidden",
            "P : d_asdot_c C # sun",
        ],
        notes=[
            r"数学前提是 \(Q\) 为秩 2 退化曲线；接口不校验，对非退化曲线会返回伴随矩阵某列的代数值，并非几何点。",
            "对秩 1 二重直线，伴随矩阵为零矩阵，输出零点。",
        ],
        related=["c_asconic_d", "l_asline_c", "x_asxline_c"],
    ),
    spec(
        "d_conj_d",
        "点复共轭",
        "逐分量取复共轭，把虚圆点 I 与 J 互换。",
        r"""<p>复共轭对点 \(\mathbf p=(x:y:z)\) 的作用是</p>
\[
\overline{\mathbf p}=(\bar x:\bar y:\bar z).
\]
<p>它是射影平面上的反全纯对合：\(\overline{\overline{\mathbf p}}=\mathbf p\)，并把 \(I=(1:i:0)\) 与 \(J=(1:-i:0)\) 互换。实点（允许整体带非零复相位）在射影意义下是共轭不动点。</p>""",
        [
            "A : d_xy_f_f 1 1 # sky",
            "Ac : d_conj_d A # sun",
        ],
        notes=[
            "实点作为射影点固定；演示中两者位置重合，说明共轭不改变实几何。",
            "共轭不是射影变换，而是反全纯映射；它与复曲线上的虚点、焦点对密切相关。",
        ],
        related=["l_conj_l", "c_conj_c", "circular-points"],
    ),
    spec(
        "d_symm_d_d",
        "点关于点对称",
        "以另一为中心的仿射中心对称 x' = 2C − x。",
        r"""<p>关于中心 \(C=(c_x:c_y:c_z)\) 的中心对称为齐次线性变换</p>
\[
H_C=\begin{pmatrix}-c_z&0&2c_x\\0&-c_z&2c_y\\0&0&c_z\end{pmatrix},
\qquad \mathbf p' = H_C\mathbf p .
\]
<p>在仿射坐标 \(c_z=1\) 下即 \(\mathbf p'=2C-\mathbf p\)。矩阵形式与各点代表性缩放无关，可直接作用于点、线和圆锥曲线。</p>""",
        [
            "A : d_xy_f_f 1.5 1.2 # red",
            "O : d_xy_f_f -0.5 0 # sky",
            "B : d_symm_d_d A O # sun",
        ],
        notes=[
            r"中心在无穷远（\(c_z=0\)）时矩阵奇异，点被自然压到无穷远/零对象，不做回退。",
        ],
        related=["l_symm_l_d", "c_symm_c_d", "d_mid_d_d"],
    ),
    spec(
        "d_symm_d_l",
        "点关于直线对称",
        "关于直线的镜像反射（欧氏垂直平分结构）。",
        r"""<p>直线 \(l=(a:b:c)\) 的反射矩阵为</p>
\[
H_l=\begin{pmatrix}
a^2+b^2-2a^2&-2ab&-2ac\\
-2ab&a^2+b^2-2b^2&-2bc\\
0&0&a^2+b^2
\end{pmatrix},
\qquad \mathbf p'=H_l\mathbf p,
\]
<p>在仿射坐标中即 \(\mathbf p'=\mathbf p-2\frac{ax+by+c}{a^2+b^2}(a,b)\)。这个公式由虚圆点绝对二次曲线诱导的垂直结构定义，因此对复系数直线同样成立。</p>""",
        [
            "A : d_xy_f_f 1.5 1 # red",
            "L1 : d_xy_f_f -2 -1 # hidden",
            "L2 : d_xy_f_f 2 1 # hidden",
            "l : l_join_d_d L1 L2 # navy",
            "B : d_symm_d_l A l # sun",
        ],
        notes=[
            "轴为无穷远直线或零直线时反射矩阵为零/奇异，输出零对象。",
            "直线在无穷远、点在轴上等情形由公式自然处理，不做特殊分支。",
        ],
        related=["l_symm_l_l", "c_symm_c_l", "d_symm_d_d"],
    ),
    spec(
        "d_polar_l_c",
        "直线的极点",
        "直线关于圆锥曲线的极点 p ∝ adj(Q) l。",
        r"""<p>对圆锥曲线 \(Q\) 与直线 \(\mathbf l\)，极点满足 \(\mathbf l\propto Q\mathbf p\)，即</p>
\[
\mathbf p\propto Q^{-1}\mathbf l\propto \operatorname{adj}(Q)\mathbf l.
\]
<p>当直线与曲线相切时，极点就是切点；当直线是无穷远直线时，极点是曲线中心。使用伴随矩阵使退化曲线也保持全函数。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "L1 : d_xy_f_f 2 -2 # red",
            "L2 : d_xy_f_f 2 2 # sky",
            "l : l_join_d_d L1 L2 # forest",
            "P : d_polar_l_c l C # sun",
        ],
        notes=[
            "零直线关于非退化曲线的极点为零点；退化曲线的极点可能为零或非唯一，取决于伴随矩阵的秩。",
            "直线过中心时极点落在无穷远直线上。",
        ],
        related=["l_polar_d_c", "conic-sections", "d_center_c"],
    ),
    spec(
        "d_dissocExcl_dd_d",
        "消骈·排除已知点",
        "从骈点中排除离已知点较近的分点，输出另一个分点。",
        r"""<p>骈点 \(\{P,Q\}\) 本身不区分两分点。给定已知点 \(R\)，比较欧氏仿射距离</p>
\[
d_P=\|P-R\|,\qquad d_Q=\|Q-R\|,
\]
<p>排除较近者（视为与 \(R\) 重合的那个分点），返回较远者；当 \(d_P=d_Q\) 时固定排除存储中的第一个分点 \(P\)，返回 \(Q\)，以保证确定性。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "L1 : d_xy_f_f -2 0 # hidden",
            "L2 : d_xy_f_f 2 0 # hidden",
            "l : l_join_d_d L1 L2 # forest",
            "DD : dd_ins_c_l C l # hidden",
            "R : d_xy_f_f 1.5 0 # red",
            "P : d_dissocExcl_dd_d DD R # sun",
        ],
        notes=[
            "该方法本质上使用欧氏距离，不是射影不变构造；拖动使已知点跨越中垂线时输出会切换到另一分点。",
            "无穷远点或复点的距离不是有限实数，比较按非有限值的确定性顺序进行，不做额外回退。",
            "若只想完整保留一对交点，应直接使用骈点；若已经知道其中一个交点，可用本方法提取另一个。",
        ],
        related=["du-dot", "d_d_dissoc_dd", "dd_ins_c_l"],
    ),
    spec(
        "d_d_d_td",
        "汆点三顶点解构",
        "按存储顺序拆出汆点的三个点。",
        r"""<p>汆点 \(T=\{P,Q,R\}\) 在几何上无序，但内部按构造时的输入顺序保存三个点。本方法返回三元组</p>
\[
(T_0,T_1,T_2)=(P,Q,R),
\]
<p>对应输出名依次为三个点。存储顺序与构造输入一致；几何上交换名字不影响三角形本身。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "P Q R : d_d_d_td T # sun",
        ],
        notes=[
            "输出顺序是存储顺序，而不是按坐标排序；交换构造实参会重排三个名字。",
            "重复点名不合法；三个输出放在同一行以保持一组多输出。",
        ],
        related=["tri-dot", "td_d_d_d", "tl_sides_td"],
    ),
    spec(
        "d_centroid_td",
        "汆点重心",
        "三角形三个顶点的仿射重心 (P+Q+R)/3。",
        r"""<p>对汆点 \(T=\{P,Q,R\}\)，重心是三点等权仿射组合：</p>
\[
G=\frac{P+Q+R}{3},
\]
<p>实现沿用齐次消去代表元缩放的 <code>affine_combo</code>：</p>
\[
G=\bigl(P_xQ_zR_z+Q_xP_zR_z+R_xP_zQ_z:\cdots:3P_zQ_zR_z\bigr).
\]
<p>它是仿射概念，只依赖无穷远直线，对三点置换对称。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "G : d_centroid_td T # sun",
        ],
        notes=[
            "顶点位于无穷远或点重复时，齐次公式自然落到无穷远或零对象。",
        ],
        related=["tri-dot", "td_d_d_d"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "d_circumcenter_td",
        "汆点外心",
        "两条边中垂线的交点（欧氏外接圆圆心）。",
        r"""<p>外心是到三个顶点距离相等的点。内核不通过坐标公式，而是作两条边的中垂线并求交：</p>
\[
O = \operatorname{perp\_bisector}(P,Q)\cap \operatorname{perp\_bisector}(Q,R).
\]
<p>中垂线由边中点与垂直方向构造；三点共线时两条中垂线平行，交点自然落在法向无穷远点。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "O : d_circumcenter_td T # sun",
        ],
        notes=[
            "三点共线时输出法向无穷远点而不是失败；三点中有复点时中垂线使用复度量公式。",
        ],
        related=["tri-dot", "c_circumcircle_td", "d_orthocenter_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "d_orthocenter_td",
        "汆点垂心",
        "两条高线的交点。",
        r"""<p>垂心是三条高线的公共交点。内核取两条高线求交：</p>
\[
H = \bigl(\text{过 }P\perp QR\bigr)\cap\bigl(\text{过 }Q\perp RP\bigr).
\]
<p>高线通过 <code>Line::perpendicular_through</code> 构造，共线三角形时高线平行，垂心落在法向无穷远点。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "H : d_orthocenter_td T # sun",
        ],
        notes=[
            "共线三点时输出法向无穷远点；重复点时高线可能退化为零直线，交点为零点。",
        ],
        related=["tri-dot", "d_circumcenter_td", "l_euler_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "d_incenter_td",
        "汆点内心",
        "用带正实边长重心坐标求内心 (aP+bQ+cR)/(a+b+c)。",
        r"""<p>设三角顶点为 \(P,Q,R\)，对边长度为 \(a=|QR|,\ b=|RP|,\ c=|PQ|\)，内心用边长加权仿射组合：</p>
\[
I=\frac{aP+bQ+cR}{a+b+c}.
\]
<p>实数非退化三角形中这正是三条内角平分线的交点，即三个内/旁切圆中唯一的内部圆心。复三角形中距离取复数主值平方根，结果会落在四个内/旁心之一。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "In : d_incenter_td T # sun",
        ],
        notes=[
            "实三角形的结果与顶点排列、边与顶点存储顺序无关。",
            "复三角形沿同一代数分支；拖动经过分支切割时可能在四个等距圆心之间跳变。",
        ],
        related=["tri-dot", "c_incircle_td", "td_intouch_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "d_gergonne_td",
        "汆点热尔冈点",
        "顶点与内切圆对边切点连线的交点（塞瓦共点）。",
        r"""<p>记内切圆在三边 \(QR,RP,PQ\) 上的切点为 \(T_P,T_Q,T_R\)。由热尔冈定理，三条塞瓦线 \(PT_P,QT_Q,RT_R\) 共点，该点即热尔冈点：</p>
\[
G_e = (P T_P)\cap(Q T_Q)\cap(R T_R).
\]
<p>内核用 <code>intouch</code> 求三切点，再取前两条塞瓦线求交。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "CI : c_incircle_td T # navy",
            "G : d_gergonne_td T # sun",
        ],
        notes=[
            "退化三角形（共线或重合点）会使切点/塞瓦线退化，交点可能为零或重合点。",
            "复三角形沿用同一分支，内切点与热尔冈点随之一起连续/分支变化。",
        ],
        related=["tri-dot", "td_intouch_td", "d_nagel_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "d_nagel_td",
        "汆点奈格尔点",
        "顶点与旁切圆对应边切点连线的交点。",
        r"""<p>三个旁切圆与对应边（或延长线）的切点组成旁切点汆点。奈格尔点是三条塞瓦线 \(P E_P, Q E_Q, R E_R\) 的共点：</p>
\[
N = (P E_P)\cap(Q E_Q),
\]
<p>内核通过 <code>extouch()</code> 得到三个旁切接触点后求交，是热尔冈点的等角/对偶伴随结构。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "N : d_nagel_td T # sun",
        ],
        notes=[
            "复三角形按主值边长分支给出，与热尔冈点共用同一套内/旁切分支。",
            "退化输入自然传播为零/退化交点。",
        ],
        related=["tri-dot", "td_extouch_td", "d_gergonne_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "d_ninecenter_td",
        "汆点九点圆心",
        "外心与垂心的中点，九点圆圆心。",
        r"""<p>九点圆心是外心 \(O\) 与垂心 \(H\) 的中点：</p>
\[
N=\frac{O+H}{2}.
\]
<p>它同时也是外接圆与九点圆位似中心关系的体现。实现直接取 <code>circumcenter().mid(&orthocenter())</code>，无需先构造九点圆。</p>""",
        [
            "A : d_xy_f_f 0 0 # red",
            "B : d_xy_f_f 2 0 # sky",
            "C : d_xy_f_f 0.5 1.5 # forest",
            "T : td_d_d_d A B C # hidden",
            "N : d_ninecenter_td T # sun",
        ],
        notes=[
            "对直角三角形，外心与垂心/重心等共点关系由齐次中点公式自然处理。",
            "共线三角形时外心与垂心都在法向无穷远方向，中点落在无穷远或零对象。",
        ],
        related=["tri-dot", "c_ninepoint_td", "l_euler_td"],
        view=(0.8, 0.6, 2.0),
    ),
    spec(
        "d_radcenter_tc",
        "汆圆根心",
        "汆圆三个圆的根心（两两根轴交点）。",
        r"""<p>对汆圆 \(TC=\{C_1,C_2,C_3\}\)，根心是</p>
\[
R = \operatorname{axis}(C_1,C_2)\cap\operatorname{axis}(C_1,C_3),
\]
<p>实现直接复用 <code>Conic::circle_radical_center</code>；若成员为广义圆或退化，根轴公式仍代数成立。</p>""",
        [
            "O1 : d_xy_f_f -1 0 # hidden",
            "O2 : d_xy_f_f 1.1 0.4 # hidden",
            "O3 : d_xy_f_f 0.1 -1 # hidden",
            "C1 : c_circle_cr_d_f O1 1.2 # navy",
            "C2 : c_circle_cr_d_f O2 1.3 # forest",
            "C3 : c_circle_cr_d_f O3 1.4 # ube",
            "TC : tc_c_c_c C1 C2 C3 # hidden",
            "R : d_radcenter_tc TC # sun",
        ],
        notes=[
            "<code>tc_c_c_c</code> 不校验成员必须是圆；非圆成员只按圆的系数公式产生代数结果。",
            "三圆同心且相异时根轴退化为无穷远直线，交点随之为无穷远/零对象。",
        ],
        related=["tri-circle", "d_radcenter_c_c_c", "tc_c_c_c"],
    ),
    spec(
        "d_d_ins_c_l",
        "曲线与直线两交点解构",
        "把直线∩圆锥曲线的骈点按存储顺序拆成两个点。",
        r"""<p>先求曲线 \(C\) 与直线 \(l\) 的交点骈点 \(\{P,Q\}\)，再按存储顺序输出两个点。底层用对称矩阵与反对称叉乘矩阵 \(([l]_\times^{\mathsf T}Q[l]_\times)\) 的秩 1 分解得到两条直线、读出两点，完全在复数域上工作。</p>
<p>由于两个交点作为骈点在几何上无序，拆开后“第一个/第二个”只是当前代数分解的存储顺序；跨过相切或进入复域再返回时，两个输出名可能交换。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "L1 : d_xy_f_f -2 0.4 # hidden",
            "L2 : d_xy_f_f 2 0.4 # hidden",
            "l : l_join_d_d L1 L2 # forest",
            "P Q : d_d_ins_c_l C l # sun sky",
        ],
        notes=[
            "两输出顺序不保证随拖动连续：若需要无序整体用 <code>dd_ins_c_l</code>；若已知其中一点，用 <code>d_dissocExcl_dd_d</code>。",
            "相切时两点重合；相离时两点为共轭复点（不绘制）；零曲线/零直线输出两个零点。",
        ],
        related=["dd_ins_c_l", "du-dot", "d_dissocExcl_dd_d"],
    ),
    spec(
        "d_d_dissoc_dd",
        "骈点解构",
        "把骈点按存储顺序拆成两个单点。",
        r"""<p>骈点 \(D=\{P,Q\}\) 无序，解构返回存储顺序下的两个分点 \((P,Q)\)。没有几何选择条件时，输出顺序只是代数表示顺序；同一个骈点可由不同分解得到不同存储顺序。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "U : d_xy_f_f 2 0 # hidden",
            "V : d_xy_f_f 0 1.5 # hidden",
            "C : c_conic_cde_d_d_d O U V # navy",
            "L1 : d_xy_f_f -2 0.4 # hidden",
            "L2 : d_xy_f_f 2 0.4 # hidden",
            "l : l_join_d_d L1 L2 # forest",
            "DD : dd_ins_c_l C l # hidden",
            "P Q : d_d_dissoc_dd DD # sun sky",
        ],
        notes=[
            "两个输出的几何对应关系没有射影/拓扑意义；不要在拖拽场景中假设 P 始终对应同一支交点。",
            "需要“排除已知点”的确定性选择请用 <code>d_dissocExcl_dd_d</code>。",
        ],
        related=["du-dot", "d_d_ins_c_l", "d_dissocExcl_dd_d"],
    ),
    spec(
        "d_invert_d_c",
        "点关于圆反演",
        "圆反演：P' = O + r²/|P−O|² · (P−O)，广义直线圆退化为镜像。",
        r"""<p>设圆 \(C\) 的齐次矩阵为圆系数形式 \(A(x^2+y^2)+2Dxz+2Eyz+Fz^2=0\)。实现用中心化齐次多项式构造反演像：圆心映射为零点，非 \(I,J\) 的无穷远点映射回圆心，圆上点固定。</p>
<p>当 \(A=0\) 时圆退化为广义直线，公式自动变为关于该直线的镜像反射。这是射影平面上的标准 Cremona 二次变换在圆上的限制。</p>""",
        [
            "O : d_xy_f_f 0 0 # hidden",
            "C : c_circle_cr_d_f O 1.5 # navy",
            "P : d_xy_f_f 0.75 0.5 # red",
            "Q : d_invert_d_c P C # sun",
        ],
        notes=[
            "圆内部的点反演到圆外，反之亦然；圆心是反演的基点，映射到零对象 (0:0:0)。",
            "接口不校验第二个实参一定是圆；对任意圆锥曲线只按圆系数公式做代数延拓，未必是几何反演。",
            "反演由圆/广义直线系数定义，对复点同样成立；圆上点数值上可能不严格不动，需容差比较。",
        ],
        related=["c_invert_c_c", "c_invert_l_c", "c_circle_cr_d_f"],
    ),
]
