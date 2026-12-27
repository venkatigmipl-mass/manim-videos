from manim import *

class TaxSavingsGraph(Scene):
    def construct(self):
        # Transparent background-க்கு ஏற்றவாறு clear settings
        self.camera.background_opacity = 0

        # Title
        title = Text("1099 Tax Bill Comparison ($85k Income)", font_size=34, weight=BOLD, color=WHITE)
        title.to_edge(UP, buff=0.6)

        # Bar Chart
        chart = BarChart(
            values=[18500, 14200, 11800],
            bar_names=["No Write-offs", "Home Office", "Full Strategy"],
            y_range=[0, 22000, 5000],
            y_length=4.2,
            x_length=8.2,
            bar_colors=["#38bdf8", "#0284c7", "#10b981"],
            bar_width=1.1,
            axis_config={"color": "#64748b", "stroke_width": 3},
        ).shift(DOWN * 0.4)

        # Value Labels above bars
        labels = chart.get_bar_labels(
            color=WHITE, font_size=26, label_constructor=Text
        )

        # Smooth Animation Sequence
        self.play(Write(title), run_time=0.8)
        self.play(Create(chart.axes), run_time=0.7)
        self.play(LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in chart.bars], lag_ratio=0.35), run_time=1.8)
        self.play(FadeIn(labels, shift=UP * 0.2), run_time=0.6)

        # Highlight Savings Arrow ($18.5k -> $11.8k)
        savings_text = Text("You Save: $6,700!", font_size=32, weight=BOLD, color="#34d399")
        savings_text.next_to(chart.bars[2], UP, buff=0.9)
        box = SurroundingRectangle(savings_text, color="#10b981", buff=0.18, corner_radius=0.15)

        self.play(Write(savings_text), Create(box), run_time=0.9)
        self.wait(2.5)
