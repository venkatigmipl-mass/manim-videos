from manim import *

class SalaryBattle(Scene):
    def construct(self):
        # Dark-mode corporate background
        self.camera.background_color = "#07090f"

        # ── SCENE 1: HOOK ──
        hook_top = Text("EARNING $75,000 A YEAR?", font_size=40, weight=BOLD, color=WHITE)
        hook_sub = Text("How much do you ACTUALLY keep?", font_size=30, color="#38bdf8").next_to(hook_top, DOWN, buff=0.4)
        vs_badge = Text("TEXAS  vs  CALIFORNIA", font_size=34, weight=BOLD, color="#facc15").next_to(hook_sub, DOWN, buff=0.6)

        self.play(Write(hook_top), run_time=0.9)
        self.play(FadeIn(hook_sub, shift=UP * 0.2), run_time=0.7)
        self.play(FadeIn(vs_badge, scale=0.85), run_time=0.7)
        self.wait(2.0)

        self.play(FadeOut(hook_top), FadeOut(hook_sub), FadeOut(vs_badge), run_time=0.6)

        # ── SCENE 2: TITLE + BASE CHART ──
        title = Text("Annual Take-Home Pay ($75,000 Gross)", font_size=32, weight=BOLD, color=WHITE)
        title.to_edge(UP, buff=0.55)
        base_line = Line(LEFT * 4.5, RIGHT * 4.5, color="#475569", stroke_width=4).shift(DOWN * 2.0)

        # Data (Approximate 2026 Single Filer estimates)
        names = ["Gross Salary", "Texas Take-Home", "California Take-Home"]
        values = [75000, 58800, 54200]
        val_texts = ["$75,000", "$58,800", "$54,200"]
        colors = ["#64748b", "#10b981", "#f43f5e"]

        max_val = 85000
        max_h = 3.8
        x_pos = [-2.9, 0.0, 2.9]

        bars = VGroup()
        v_labels = VGroup()
        n_labels = VGroup()

        for i in range(3):
            h = (values[i] / max_val) * max_h
            bar = Rectangle(width=1.45, height=h, fill_color=colors[i], fill_opacity=1, stroke_width=0)
            bar.move_to([x_pos[i], base_line.get_y() + h / 2, 0])
            bars.add(bar)

            vl = Text(val_texts[i], font_size=26, weight=BOLD, color=WHITE)
            vl.next_to(bar, UP, buff=0.2)
            v_labels.add(vl)

            nl = Text(names[i], font_size=20, color="#cbd5e1")
            nl.next_to([x_pos[i], base_line.get_y(), 0], DOWN, buff=0.25)
            n_labels.add(nl)

        self.play(Write(title), Create(base_line), run_time=0.8)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.35), run_time=1.8)
        self.play(FadeIn(v_labels, shift=UP * 0.15), FadeIn(n_labels, shift=UP * 0.15), run_time=0.7)
        self.wait(2.0)

        # ── SCENE 3: HIGHLIGHT TAX DIFFERENCE (No Overlap) ──
        diff_label = Text("Texas Keeps ~$4,600 MORE/yr", font_size=26, weight=BOLD, color="#34d399")
        diff_label.move_to([1.45, 2.15, 0])
        diff_box = SurroundingRectangle(diff_label, color="#10b981", buff=0.16, corner_radius=0.12)

        self.play(Write(diff_label), Create(diff_box), run_time=0.9)
        self.wait(3.0)

        # ── SCENE 4: 5-YEAR IMPACT ──
        self.play(
            FadeOut(bars), FadeOut(v_labels), FadeOut(n_labels),
            FadeOut(base_line), FadeOut(diff_label), FadeOut(diff_box), FadeOut(title),
            run_time=0.7
        )

        end_title = Text("Over 5 Years, That Difference Is...", font_size=32, color="#cbd5e1").shift(UP * 1.1)
        end_num = Text("~$23,000", font_size=64, weight=BOLD, color="#10b981").next_to(end_title, DOWN, buff=0.35)
        end_note = Text("Just from State Income Tax alone!", font_size=24, color="#94a3b8").next_to(end_num, DOWN, buff=0.35)

        self.play(FadeIn(end_title, shift=UP * 0.2), run_time=0.7)
        self.play(FadeIn(end_num, scale=0.8), run_time=0.8)
        self.play(Write(end_note), run_time=0.7)
        self.wait(3.0)
