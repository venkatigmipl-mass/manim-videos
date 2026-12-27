from manim import *

class SalaryBattle8Min(Scene):
    def construct(self):
        self.camera.background_color = "#07090f"

        # ── CHAPTER 1: HOOK & INTRO (0:00 - 0:45) ──
        h1 = Text("EARNING $75,000 A YEAR", font_size=44, weight=BOLD, color=WHITE)
        h2 = Text("Feels like a solid milestone... until taxes hit.", font_size=26, color="#94a3b8").next_to(h1, DOWN, buff=0.35)
        h3 = Text("TEXAS  vs  CALIFORNIA", font_size=36, weight=BOLD, color="#facc15").next_to(h2, DOWN, buff=0.55)
        h4 = Text("Full 2026 Paycheck, Tax, Rent & Wealth Breakdown", font_size=22, color="#38bdf8").next_to(h3, DOWN, buff=0.35)

        self.play(Write(h1), run_time=1.2)
        self.wait(3)
        self.play(FadeIn(h2, shift=UP * 0.2), run_time=1.0)
        self.wait(6)
        self.play(FadeIn(h3, scale=0.85), run_time=1.0)
        self.wait(6)
        self.play(FadeIn(h4, shift=UP * 0.2), run_time=1.0)
        self.wait(25.8)
        self.play(FadeOut(VGroup(h1, h2, h3, h4)), run_time=1.0)

        # ── CHAPTER 2: THE GROSS PAYCHECK REALITY (0:45 - 1:30) ──
        c2_title = Text("Chapter 1: Where Every Dollar Starts", font_size=30, weight=BOLD, color="#38bdf8").to_edge(UP, buff=0.6)
        gross_box = RoundedRectangle(width=6.0, height=2.2, corner_radius=0.2, color="#38bdf8", fill_color="#0f172a", fill_opacity=0.9)
        gross_lbl = Text("ANNUAL GROSS SALARY", font_size=22, color="#94a3b8").move_to(gross_box.get_center() + UP * 0.45)
        gross_val = Text("$75,000 / year", font_size=46, weight=BOLD, color=WHITE).move_to(gross_box.get_center() + DOWN * 0.2)
        monthly_gross = Text("= $6,250 / month  |  ~$2,885 bi-weekly", font_size=24, color="#34d399").next_to(gross_box, DOWN, buff=0.5)

        self.play(Write(c2_title), Create(gross_box), run_time=1.2)
        self.play(FadeIn(gross_lbl), Write(gross_val), run_time=1.5)
        self.wait(12)
        self.play(FadeIn(monthly_gross, shift=UP * 0.2), run_time=1.0)
        self.wait(28.3)
        self.play(FadeOut(VGroup(c2_title, gross_box, gross_lbl, gross_val, monthly_gross)), run_time=1.0)

        # ── CHAPTER 3: FEDERAL TAXES (SAME FOR BOTH) (1:30 - 2:25) ──
        c3_title = Text("Chapter 2: Federal Taxes (Both States Pay)", font_size=30, weight=BOLD, color="#facc15").to_edge(UP, buff=0.6)
        items = [
            ("Gross Income", "$75,000", WHITE),
            ("Standard Deduction (Single)", "-$15,000", "#94a3b8"),
            ("Federal Income Tax", "-$10,460", "#fb7185"),
            ("Social Security (6.2%)", "-$4,650", "#fb7185"),
            ("Medicare (1.45%)", "-$1,088", "#fb7185"),
        ]
        rows = VGroup()
        for idx, (label, val, col) in enumerate(items):
            l_txt = Text(label, font_size=25, color="#cbd5e1")
            v_txt = Text(val, font_size=26, weight=BOLD, color=col)
            l_txt.move_to([-2.4, 1.4 - idx * 0.85, 0], aligned_edge=LEFT)
            v_txt.move_to([3.2, 1.4 - idx * 0.85, 0], aligned_edge=RIGHT)
            rows.add(VGroup(l_txt, v_txt))

        self.play(Write(c3_title), run_time=1.0)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.8)
            self.wait(8)
        self.wait(9.0)
        self.play(FadeOut(VGroup(c3_title, rows)), run_time=1.0)

        # ── CHAPTER 4: ANNUAL TAKE-HOME BAR CHART (2:25 - 3:20) ──
        c4_title = Text("Annual Take-Home Pay ($75,000 Gross)", font_size=32, weight=BOLD, color=WHITE).to_edge(UP, buff=0.55)
        base_line = Line(LEFT * 4.8, RIGHT * 4.8, color="#475569", stroke_width=4).shift(DOWN * 2.0)

        names = ["Gross Salary", "Texas", "California"]
        values = [75000, 58800, 54200]
        val_texts = ["$75,000", "$58,800", "$54,200"]
        colors = ["#64748b", "#10b981", "#f43f5e"]

        bars, v_labels, n_labels = VGroup(), VGroup(), VGroup()
        x_pos = [-3.1, 0.0, 3.1]
        for i in range(3):
            h = (values[i] / 85000) * 3.8
            bar = Rectangle(width=1.45, height=h, fill_color=colors[i], fill_opacity=1, stroke_width=0)
            bar.move_to([x_pos[i], base_line.get_y() + h / 2, 0])
            bars.add(bar)
            v_labels.add(Text(val_texts[i], font_size=26, weight=BOLD, color=WHITE).next_to(bar, UP, buff=0.2))
            n_labels.add(Text(names[i], font_size=24, color="#cbd5e1").next_to([x_pos[i], base_line.get_y(), 0], DOWN, buff=0.28))

        self.play(Write(c4_title), Create(base_line), run_time=1.0)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.4), run_time=2.5)
        self.play(FadeIn(v_labels), FadeIn(n_labels), run_time=1.0)
        self.wait(15)

        diff_label = Text("Texas Keeps ~$4,600 MORE/yr", font_size=24, weight=BOLD, color="#34d399").move_to([1.55, 2.25, 0])
        diff_box = SurroundingRectangle(diff_label, color="#10b981", buff=0.14, corner_radius=0.12)
        self.play(Write(diff_label), Create(diff_box), run_time=1.0)
        self.wait(33.5)
        self.play(FadeOut(VGroup(c4_title, base_line, bars, v_labels, n_labels, diff_label, diff_box)), run_time=1.0)

        # ── CHAPTER 5: MONTHLY SPLIT-SCREEN (3:20 - 4:15) ──
        c5_title = Text("Chapter 3: Monthly Paycheck Reality", font_size=30, weight=BOLD, color=WHITE).to_edge(UP, buff=0.6)
        divider = Line(UP * 1.8, DOWN * 2.2, color="#334155", stroke_width=3)

        tx_group = VGroup(
            Text("TEXAS", font_size=32, weight=BOLD, color="#10b981").move_to([-3.0, 1.3, 0]),
            Text("$4,900 / mo", font_size=36, weight=BOLD, color=WHITE).move_to([-3.0, 0.4, 0]),
            Text("State Income Tax: $0", font_size=22, color="#34d399").move_to([-3.0, -0.3, 0]),
            Text("Property Tax Risk: Higher", font_size=20, color="#94a3b8").move_to([-3.0, -0.9, 0]),
        )
        ca_group = VGroup(
            Text("CALIFORNIA", font_size=32, weight=BOLD, color="#f43f5e").move_to([3.0, 1.3, 0]),
            Text("$4,516 / mo", font_size=36, weight=BOLD, color=WHITE).move_to([3.0, 0.4, 0]),
            Text("State Income Tax: ~$383/mo", font_size=22, color="#fb7185").move_to([3.0, -0.3, 0]),
            Text("SDI / Payroll Tax: ~1.1%", font_size=20, color="#94a3b8").move_to([3.0, -0.9, 0]),
        )

        self.play(Write(c5_title), Create(divider), run_time=1.0)
        self.play(FadeIn(tx_group, shift=RIGHT * 0.2), run_time=1.2)
        self.wait(15)
        self.play(FadeIn(ca_group, shift=LEFT * 0.2), run_time=1.2)
        self.wait(35.6)
        self.play(FadeOut(VGroup(c5_title, divider, tx_group, ca_group)), run_time=1.0)

        # ── CHAPTER 6: RENT & LIVING COSTS (4:15 - 5:15) ──
        c6_title = Text("Chapter 4: Rent, Food & Everyday Costs", font_size=30, weight=BOLD, color="#38bdf8").to_edge(UP, buff=0.6)
        tx_costs = VGroup(
            Text("TEXAS MONTHLY", font_size=26, weight=BOLD, color="#10b981"),
            Text("1BR Rent: ~$1,400", font_size=23, color="#cbd5e1"),
            Text("Groceries: ~$400", font_size=23, color="#cbd5e1"),
            Text("Gas & Auto: ~$280", font_size=23, color="#cbd5e1"),
            Text("Utilities: ~$220", font_size=23, color="#cbd5e1"),
            Text("Remaining: ~$2,600", font_size=26, weight=BOLD, color="#34d399"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([-3.0, -0.2, 0])

        ca_costs = VGroup(
            Text("CALIFORNIA MONTHLY", font_size=26, weight=BOLD, color="#f43f5e"),
            Text("1BR Rent: ~$2,200", font_size=23, color="#cbd5e1"),
            Text("Groceries: ~$480", font_size=23, color="#cbd5e1"),
            Text("Gas & Auto: ~$360", font_size=23, color="#cbd5e1"),
            Text("Utilities: ~$240", font_size=23, color="#cbd5e1"),
            Text("Remaining: ~$1,236", font_size=26, weight=BOLD, color="#facc15"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([3.0, -0.2, 0])

        self.play(Write(c6_title), run_time=1.0)
        self.play(FadeIn(tx_costs, shift=UP * 0.2), run_time=1.5)
        self.wait(18)
        self.play(FadeIn(ca_costs, shift=UP * 0.2), run_time=1.5)
        self.wait(37.0)
        self.play(FadeOut(VGroup(c6_title, tx_costs, ca_costs)), run_time=1.0)

        # ── CHAPTER 7: THE HIDDEN GAP (5:15 - 6:00) ──
        c7_t1 = Text("THE REAL MONTHLY GAP", font_size=34, weight=BOLD, color="#94a3b8").shift(UP * 1.1)
        c7_num = Text("~$1,364 / month", font_size=58, weight=BOLD, color="#10b981").next_to(c7_t1, DOWN, buff=0.35)
        c7_sub = Text("That's ~$16,368 every single year left over in Texas.", font_size=24, color="#cbd5e1").next_to(c7_num, DOWN, buff=0.4)

        self.play(FadeIn(c7_t1), Write(c7_num), run_time=1.5)
        self.wait(12)
        self.play(FadeIn(c7_sub, shift=UP * 0.2), run_time=1.0)
        self.wait(29.5)
        self.play(FadeOut(VGroup(c7_t1, c7_num, c7_sub)), run_time=1.0)

        # ── CHAPTER 8: 10-YEAR COMPOUNDING GRAPH (6:00 - 7:05) ──
        c8_title = Text("Chapter 5: Investing the Difference (10 Years)", font_size=30, weight=BOLD, color=WHITE).to_edge(UP, buff=0.6)
        c8_sub = Text("Assuming $1,364/mo invested at 7% avg annual return", font_size=22, color="#94a3b8").next_to(c8_title, DOWN, buff=0.25)

        x_axis = Line([-4.2, -1.8, 0], [4.2, -1.8, 0], color="#475569", stroke_width=3)
        y_axis = Line([-4.2, -1.8, 0], [-4.2, 1.4, 0], color="#475569", stroke_width=3)
        pts = [[-4.2, -1.8, 0], [-2.5, -1.3, 0], [-0.8, -0.65, 0], [0.9, 0.1, 0], [2.6, 0.8, 0], [4.0, 1.4, 0]]
        curve = VMobject(color="#10b981", stroke_width=5).set_points_smoothly(pts)
        y_end = Text("~$236,000", font_size=36, weight=BOLD, color="#34d399").next_to(pts[-1], UP, buff=0.2)
        yr0 = Text("Year 0", font_size=20, color="#94a3b8").next_to([-4.2, -1.8, 0], DOWN, buff=0.2)
        yr10 = Text("Year 10", font_size=20, color="#94a3b8").next_to([4.0, -1.8, 0], DOWN, buff=0.2)

        self.play(Write(c8_title), FadeIn(c8_sub), Create(x_axis), Create(y_axis), FadeIn(yr0), FadeIn(yr10), run_time=1.5)
        self.play(Create(curve), run_time=4.0)
        self.play(Write(y_end), run_time=1.0)
        self.wait(57.5)
        self.play(FadeOut(VGroup(c8_title, c8_sub, x_axis, y_axis, curve, y_end, yr0, yr10)), run_time=1.0)

        # ── CHAPTER 9: FINAL VERDICT & OUTRO (7:05 - 8:00) ──
        v1 = Text("Which State Wins?", font_size=38, weight=BOLD, color=WHITE).shift(UP * 1.1)
        v2 = Text("Texas: Higher Take-Home & Lower Rent", font_size=26, color="#10b981").next_to(v1, DOWN, buff=0.4)
        v3 = Text("California: Career Growth & Higher Salary Ceiling", font_size=26, color="#f43f5e").next_to(v2, DOWN, buff=0.35)
        v4 = Text("Comment your city & Subscribe for more real math!", font_size=24, color="#38bdf8").next_to(v3, DOWN, buff=0.6)

        self.play(Write(v1), run_time=1.0)
        self.play(FadeIn(v2, shift=RIGHT * 0.2), run_time=1.0)
        self.wait(12)
        self.play(FadeIn(v3, shift=LEFT * 0.2), run_time=1.0)
        self.wait(15)
        self.play(FadeIn(v4, shift=UP * 0.2), run_time=1.0)
        self.wait(23.0)
