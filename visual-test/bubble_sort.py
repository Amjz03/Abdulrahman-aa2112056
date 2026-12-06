from manim import *
class BubbleSort(Scene):
    def construct(self):
        vals=[5,2,8,1,9]
        title=Text("Bubble Sort",font_size=44).to_edge(UP)
        status=Text(" ",font_size=28).to_edge(DOWN)
        self.play(Write(title))
        def cell(v):
            sq=Square(1.1,color=WHITE,fill_color=BLUE_E,fill_opacity=0.8)
            return VGroup(sq,Text(str(v),font_size=40))
        cells=[cell(v) for v in vals]
        VGroup(*cells).arrange(RIGHT,buff=0.3)
        self.play(*[FadeIn(c) for c in cells]); self.add(status)
        def say(s,col=WHITE):
            new=Text(s,font_size=28,color=col).to_edge(DOWN)
            self.play(Transform(status,new),run_time=0.25)
        n=len(vals)
        for i in range(n-1):
            for j in range(n-1-i):
                a,b=cells[j],cells[j+1]
                self.play(a[0].animate.set_fill(YELLOW_E),b[0].animate.set_fill(YELLOW_E),run_time=0.3)
                say(f"Compare {vals[j]} and {vals[j+1]}",YELLOW)
                if vals[j]>vals[j+1]:
                    say(f"{vals[j]} > {vals[j+1]}: swap",RED)
                    self.play(a[0].animate.set_fill(RED_E),b[0].animate.set_fill(RED_E),run_time=0.2)
                    pa,pb=a.get_center(),b.get_center()
                    self.play(a.animate.move_to(pb),b.animate.move_to(pa),path_arc=PI/2,run_time=0.5)
                    cells[j],cells[j+1]=b,a; vals[j],vals[j+1]=vals[j+1],vals[j]
                self.play(cells[j][0].animate.set_fill(BLUE_E),cells[j+1][0].animate.set_fill(BLUE_E),run_time=0.2)
            self.play(cells[n-1-i][0].animate.set_fill(GREEN_E),run_time=0.25)
        self.play(cells[0][0].animate.set_fill(GREEN_E))
        say("Sorted: "+str(vals),GREEN); self.wait(1.5)
