from manim import *

class TaxSavingsGraph(Scene):
    def construct(self):
        # Transparent background
        self.camera.background_opacity = 0

        # Title
        title = Text("1099 Tax Bill Comparison ($85k Income)", font_size=34, weight=BOLD, color=WHITE)
        title.to_edge(UP, buff=0.6)

        # Data
        labels_text = ["No Write-offs", "Home Office", "Full Strategy"]
        values = [18500, 14200, 11800]
        val_strings = ["$18,500", "$14,200", "$11,800"]
        colors = ["#38bdf8", "#0284c7", "#10b981"]

        # Base line (X-axis)
        base_line = Line(LEFT * 4.5, RIGHT * 4.5, color="#64748b", stroke_width=4).shift(DOWN * 1.8)

        # Build Bars manually (Zero LaTeX)
        bars = VGroup()
        val_labels = VGroup()
        name_labels = VGroup()

        max_val = 20000
        max_height = 3.8
        x_positions = [-2.6, 0, 2.6]

        for i in range(3):
            h = (values[i] / max_val) * max_height
            bar = Rectangle(
                width=1.4,
                height=h,
                fill_color=colors[i],
                fill_opacity=1,
                stroke_width=0
            )
            bar.move_to([x_positions[i], base_line.get_y() + h / 2, 0])
            bars.add(bar)

            # Value text above bar
            v_txt = Text(val_strings[i], font_size=26, weight=BOLD, color=WHITE)
            v_txt.next_to(bar, UP, buff=0.2)
            val_labels.add(v_txt)

            # Category text below bar
            n_txt = Text(labels_text[i], font_size=22, color="#cbd5e1")
            n_txt.next_to([x_positions[i], base_line.get_y(), 0], DOWN, buff=0.25)
            name_labels.add(n_txt)

        # Smooth Animation Sequence
        self.play(Write(title), run_time=0.8)
        self.play(Create(base_line), run_time=0.5)
        self.play(
            LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in bars], lag_ratio=0.3),
            run_time=1.6
        )
        self.play(
            FadeIn(val_labels, shift=UP * 0.2),
            FadeIn(name_labels, shift=UP * 0.2),
            run_time=0.6
        )

        # Highlight Savings
        savings_text = Text("You Save: $6,700!", font_size=30, weight=BOLD, color="#34d399")
        savings_text.next_to(val_labels[2], UP, buff=0.45)
        box = SurroundingRectangle(savings_text, color="#10b981", buff=0.16, corner_radius=0.12)

        self.play(Write(savings_text), Create(box), run_time=0.9)
        self.wait(2.5)
