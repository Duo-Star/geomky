from .common import spec

TRI = [
    "A : d_xy_f_f 0 0 # red",
    "B : d_xy_f_f 1.6 0 # sky",
    "C1 : d_xy_f_f 0.4 1.2 # forest",
]
TRI_VIEW = (0.9, 0.7, 1.9)
BIG_VIEW = (0.9, 0.7, 2.6)

SPECS = [
    spec(
        "td_d_d_d",
        "汆点·三点",
        "把三个点组成无序汆点，即三角形的整体表示。",
        r"""<p>汆点 \(T=\{A,B,C\}\) 是三个射影点的无序集合。与骈点、合点一样，几何意义不依赖顺序；存储保留 \(p,q,r\) 顺序以便解构和计算。它是三角形、四心、内外切圆、九点圆等欧氏/射影构造的基本载体。</p>""",
        TRI
        + [
            "T : td_d_d_d A B C1 # sun",
        ],
        notes=[
            "Tdot 绘制展开为三个点；几何上交换三个输入点不改变三角形。",
            "三点重合/共线/含无穷远点仍合法，后续三角形构造按全函数传播退化。",
        ],
        related=["tri-dot", "tl_sides_td", "d_d_d_td"],
        view=TRI_VIEW,
    ),
    spec(
        "tl_l_l_l",
        "汆线·三线",
        "把三条直线组成无序汆线，是三线形的整体表示。",
        r"""<p>汆线 \(TL=\{l,m,n\}\) 是三条射影直线的无序集合，与汆点构成射影对偶：点 ↔ 线，连线 ↔ 交点。三条线两两相交得到三个顶点（汆点），但三线也可平行/共点/重合，退化情形照样保留在集合中。</p>""",
        TRI
        + [
            "l1 : l_join_d_d A B # hidden",
            "l2 : l_join_d_d B C1 # hidden",
            "l3 : l_join_d_d C1 A # hidden",
            "TL : tl_l_l_l l1 l2 l3 # sun",
        ],
        notes=[
            "TLine 绘制展开为三条直线；输入顺序只影响存储与解构顺序。",
            "两线平行时交点在无穷远，三线共点时三个顶点重合，均为合法汆线。",
        ],
        related=["tri-line", "td_vertices_tl", "l_l_l_tl"],
        view=TRI_VIEW,
    ),
    spec(
        "tl_sides_td",
        "汆点三边组成的汆线",
        "三角形的三条边直线：PQ、QR、RP。",
        r"""<p>对汆点 \(T=\{P,Q,R\}\)，三边为</p>
\[
l_{PQ}=P\times Q,\qquad l_{QR}=Q\times R,\qquad l_{RP}=R\times P,
\]
<p>组成汆线 <code>TLine(l_PQ, l_QR, l_RP)</code>。若两点重合，对应边为零直线。</p>""",
        TRI
        + [
            "T : td_d_d_d A B C1 # hidden",
            "Sides : tl_sides_td T # sun",
        ],
        notes=["三点共线时三条边退化为同一直线（都过三点）或其零对象形式；重复点产生零边。"],
        related=["tri-dot", "tri-line", "td_vertices_tl"],
        view=TRI_VIEW,
    ),
    spec(
        "td_vertices_tl",
        "汆线三顶点组成的汆点",
        "三条直线两两相交得到三个顶点：l∩m、m∩n、n∩l。",
        r"""<p>对汆线 \(TL=\{l,m,n\}\)，顶点为</p>
\[
P=l\times m,\qquad Q=m\times n,\qquad R=n\times l,
\]
<p>组成汆点 <code>Tdot(P,Q,R)</code>。平行线对的交点为方向无穷远点；三线共点时三个顶点重合于该点。</p>""",
        TRI
        + [
            "l1 : l_join_d_d A B # hidden",
            "l2 : l_join_d_d B C1 # hidden",
            "l3 : l_join_d_d C1 A # hidden",
            "TL : tl_l_l_l l1 l2 l3 # hidden",
            "T : td_vertices_tl TL # sun",
        ],
        notes=[
            "结果汆点在几何上对三线顺序不敏感（至多重排三个顶点）；退化时顶点可能为无穷远/零点。",
        ],
        related=["tri-line", "tri-dot", "tl_l_l_l"],
        view=TRI_VIEW,
    ),
    spec(
        "td_orthic_td",
        "汆点垂足三角形",
        "三顶点到对边的垂足组成的三角形（垂足三角形）。",
        r"""<p>对三角形 \(T=\{A,B,C\}\)，三边为 \(a=BC,b=CA,c=AB\)，垂足为</p>
\[
H_a=\operatorname{foot}(A,a),\quad
H_b=\operatorname{foot}(B,b),\quad
H_c=\operatorname{foot}(C,c),
\]
<p>其中垂足 = 边与过该点垂线的交点。输出汆点 \(\{H_a,H_b,H_c\}\)。锐角三角形垂足落在边上；钝角三角形有垂足落在延长线上；直角三角形的垂足包含顶点本身。</p>""",
        TRI
        + [
            "T : td_d_d_d A B C1 # hidden",
            "Sides : tl_sides_td T # navy dashed",
            "Oth : td_orthic_td T # sun",
        ],
        notes=["共线三角形时垂足可能退化到边/无穷远，仍由垂线求交自然定义。"],
        related=["tri-dot", "td_intouch_td", "c_ninepoint_td"],
        view=TRI_VIEW,
    ),
    spec(
        "td_intouch_td",
        "汆点内切点汆点",
        "内心到三边的垂足，也就是内切圆与三边的三个切点。",
        r"""<p>先求内心 \(I\)，再作 \(I\) 到三边的垂足：</p>
\[
T_{\text{intouch}}=\operatorname{pedal}_T(I).
\]
<p>内心到三边距离相等，因此三个垂足就是内切圆的三个切点（内切点三角形）。对实三角形这是唯一内切圆对应的一组；复三角形沿用同一主值分支。</p>""",
        TRI
        + [
            "T : td_d_d_d A B C1 # hidden",
            "CI : c_incircle_td T # navy",
            "IT : td_intouch_td T # sun",
        ],
        notes=["复三角形分支改变时，内切点集合可能对应内切或旁切圆之一。"],
        related=["tri-dot", "c_incircle_td", "td_orthic_td", "d_gergonne_td"],
        view=TRI_VIEW,
    ),
    spec(
        "td_excenters_td",
        "汆点旁心汆点",
        "三个旁心组成的汆点，用带符号边长重心坐标构造。",
        r"""<p>设边长 \(a=|QR|,b=|RP|,c=|PQ|\)，三个旁心为</p>
\[
I_a=\frac{-aP+bQ+cR}{-a+b+c},\quad
I_b=\frac{aP-bQ+cR}{a-b+c},\quad
I_c=\frac{aP+bQ-cR}{a+b-c}.
\]
<p>它们是旁切圆圆心，与内心一起构成四个到三边所在直线等距的点。实三角形中分母对应半周长关系；复三角形按主值边长分支计算。</p>""",
        TRI
        + [
            "T : td_d_d_d A B C1 # hidden",
            "EX : td_excenters_td T # sun",
        ],
        notes=[
            "退化三角形（共线）时某些分母可能为零，重心组合落到无穷远或零对象。",
            "复三角形分支可能改变内/旁心对应。",
        ],
        related=["tri-dot", "tc_excircles_td", "d_incenter_td", "td_extouch_td"],
        view=BIG_VIEW,
    ),
    spec(
        "td_extouch_td",
        "汆点旁切点汆点",
        "三个旁切圆与对应边所在直线的切点组成的汆点。",
        r"""<p>对三个旁心 \(I_a,I_b,I_c\)，分别向对边所在直线作垂足：</p>
\[
E_a=\operatorname{foot}(I_a,BC),\quad
E_b=\operatorname{foot}(I_b,CA),\quad
E_c=\operatorname{foot}(I_c,AB).
\]
<p>这些垂足是旁切圆与对应边的切点，组成旁切点三角形，是奈格尔点构造的基石。</p>""",
        TRI
        + [
            "T : td_d_d_d A B C1 # hidden",
            "ET : td_extouch_td T # sun",
        ],
        notes=["旁心可能位于三角形外，切点常落在边的延长线上；坐标仍在默认平面内。"],
        related=["tri-dot", "td_excenters_td", "d_nagel_td", "tc_excircles_td"],
        view=BIG_VIEW,
    ),
    spec(
        "td_medial_td",
        "汆点中点汆点",
        "三边中点组成的三角形（中点三角形）。",
        r"""<p>对三角形 \(T=\{P,Q,R\}\)，中点三角形为</p>
\[
M(T)=\left\{\frac{Q+R}{2},\ \frac{R+P}{2},\ \frac{P+Q}{2}\right\}.
\]
<p>它是九点圆的基础：九点圆即中点三角形的外接圆；中线三角形与原三角形位似，相似比 \(1/2\)，重心相同。</p>""",
        TRI
        + [
            "T : td_d_d_d A B C1 # hidden",
            "Sides : tl_sides_td T # sky dashed",
            "Med : td_medial_td T # sun",
        ],
        notes=["重复顶点或无穷远顶点按齐次中点公式退化。"],
        related=["tri-dot", "c_ninepoint_td", "d_centroid_td"],
        view=TRI_VIEW,
    ),
    spec(
        "td_centers_tc",
        "汆圆三圆心汆点",
        "汆圆三个成员圆的圆心组成的汆点。",
        r"""<p>对汆圆 \(TC=\{C_1,C_2,C_3\}\)，逐成员取圆心：</p>
\[
T_{\text{centers}}=\{\operatorname{center}(C_1),\operatorname{center}(C_2),\operatorname{center}(C_3)\},
\]
<p>其中 <code>Conic::circle_center()</code> 直接从广义圆系数读出 \((-D:-E:A)\)。接口不检查每个成员一定是圆；对任意圆锥曲线只给出同一系数公式的代数值。</p>""",
        [
            "O1 : d_xy_f_f -1 0 # hidden",
            "O2 : d_xy_f_f 1.1 0.4 # hidden",
            "O3 : d_xy_f_f 0.1 -1 # hidden",
            "C1 : c_circle_cr_d_f O1 0.9 # navy",
            "C2 : c_circle_cr_d_f O2 1 # forest",
            "C3 : c_circle_cr_d_f O3 1.1 # ube",
            "TC : tc_c_c_c C1 C2 C3 # hidden",
            "T : td_centers_tc TC # sun",
        ],
        notes=[
            "成员若不是广义圆，圆心公式仍会算出点但没有几何圆心含义。",
            "圆心在无穷远或成员退化时，输出对应为无穷远/零点。",
        ],
        related=["tri-circle", "tri-dot", "tc_c_c_c", "d_radcenter_tc"],
        view=(0, 0, 2.2),
    ),
    spec(
        "tc_excircles_td",
        "汆点三旁切圆",
        "三角形三个旁切圆组成的汆圆。",
        r"""<p>对每个旁心 \(I_a\)，取它到对边 \(BC\) 的垂足 \(E_a\) 作为圆上一点，构造圆</p>
\[
\Gamma_a=\text{circle}(I_a,E_a),
\]
<p>其余旁心同理；三个旁切圆作为成员组成汆圆 \(TC=\{\Gamma_a,\Gamma_b,\Gamma_c\}\)。这是“内心 + 垂足”构造在三个旁心上的自然提升。</p>""",
        TRI
        + [
            "T : td_d_d_d A B C1 # hidden",
            "TC : tc_excircles_td T # sun",
        ],
        notes=[
            "复三角形按主值边长分支可能交换内/旁切身份；三个圆仍返回合法广义圆成员。",
            "退化三角形时旁心/垂足退化，圆可能为点圆/广义直线/零对象。",
        ],
        related=["tri-circle", "tri-dot", "td_excenters_td", "c_incircle_td"],
        view=BIG_VIEW,
    ),
    spec(
        "tc_c_c_c",
        "汆圆·三圆",
        "把三个圆锥曲线（按广义圆使用）组成无序汆圆整体。",
        r"""<p>汆圆 \(TC=\{C_1,C_2,C_3\}\) 是三个（广义）圆的复合对象。成员仍用 <code>Conic</code> 表示，因此绘制、求交、根轴、反演都复用圆锥曲线接口；圆心与半径在需要时由圆系数现算，不另存副本。</p>
<p>构造器不强制校验成员真的是圆，允许任意圆锥曲线按广义圆参与后续圆系数公式。</p>""",
        [
            "O1 : d_xy_f_f -1 0 # red",
            "O2 : d_xy_f_f 1.1 0.4 # red",
            "O3 : d_xy_f_f 0.1 -1 # red",
            "C1 : c_circle_cr_d_f O1 0.9 # hidden",
            "C2 : c_circle_cr_d_f O2 1 # hidden",
            "C3 : c_circle_cr_d_f O3 1.1 # hidden",
            "TC : tc_c_c_c C1 C2 C3 # sun",
        ],
        notes=[
            "三个成员整体无序，交换成员不改变几何汆圆；存储顺序影响解构输出顺序。",
            "不校验圆性：非圆圆锥曲线只是按圆系数公式做代数延拓。",
        ],
        related=["tri-circle", "c_c_c_tc", "td_centers_tc", "d_radcenter_tc"],
        view=(0, 0, 2.2),
    ),
]
