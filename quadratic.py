from manim import *
import math

class QuadraticSolver:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
        self.d = b**2 - (4 * a * c)
    def get_discriminant(self):
        return self.d
    def get_roots(self):
        if(self.d > 0):
            x1 = round((-self.b + (math.sqrt(self.d)))/(self.a*2), 4)
            x2 = round((-self.b - (math.sqrt(self.d)))/(self.a*2), 4)
            return x1,x2
        elif(self.d == 0):
            x1 = round(-self.b / (2 * self.a), 4)
            return x1, None
        else:
            return None, None
        
    def get_steps(self):
        #the steps
        list_string = []
        list_string.append(f"{self.a}x^2 + ({self.b})x + ({self.c}) = 0")
        #step one demonstrating quadratic
        list_string.append(r"\Delta = b^2 - 4ac") #step two demonstrating delta function
        list_string.append(f"\\Delta = {abs(self.b)}^2 - 4({self.a})({self.c})") #showing the real numbers
        list_string.append(f"\\Delta = {self.b**2} - ({self.a * 4 * self.c})")
        list_string.append(f"\\Delta = {self.d}")

        x1,x2 = self.get_roots()
        if(x1 != None and x2 != None):
            list_string.append(r"\Delta > 0")
            list_string.append(r"x_1 = \frac{-b + \sqrt{\Delta}}{2a}, \quad x_2 = \frac{-b - \sqrt{\Delta}}{2a}")
            list_string.append(f"x_1 = \\frac{{-({self.b}) + \\sqrt{{{self.d}}}}}{{2 \\cdot {self.a}}}, \\quad x_2 = \\frac{{-({self.b}) - \\sqrt{{{self.d}}}}}{{2 \\cdot {self.a}}}")
            list_string.append(f"x_1 = {x1}, \\quad x_2 = {x2}")
        elif(x1 != None and x2 == None):
            list_string.append(r"\Delta = 0")
            list_string.append(r"x = \frac{-b}{2a}")
            list_string.append(f"x = \\frac{{{-self.b}}}{{{2 * self.a}}}")
            list_string.append(f"x = {x1}")
        else:
            list_string.append(r"\Delta < 0")
            list_string.append(r"x_1, x_2 \in \mathbb{C}")
        return list_string
    
    def get_axis_ranges(self):
        x1, x2 = self.get_roots()
        vertex_x = -self.b/(2 * self.a)
        vertex_y = self.a * vertex_x**2 + self.b * vertex_x + self.c

        if x1 is not None and x2 is not None:
            x_min = round(min(x1, x2)) - 2
            x_max = round(max(x1, x2)) + 2
        else:
            x_min = round(vertex_x) - 5
            x_max = round(vertex_x) + 5

        if self.a > 0:
            y_min = round(vertex_y) - 2
            y_max = round(max(vertex_y, 0)) + 4
        else:
            y_min = round(min(vertex_y, 0)) - 4
            y_max = round(vertex_y) + 2

        x_step = max(1, round((x_max - x_min) / 10))
        y_step = max(1, round((y_max - y_min) / 10))

        return [x_min, x_max, x_step], [y_min, y_max, y_step]

    def get_vertex(self):
        vx = round(-self.b / (2 * self.a), 4)
        vy = round(self.a * vx**2 + self.b * vx + self.c, 4)
        return vx, vy

class QuadraticView(Scene):
    def construct(self):
        qd = QuadraticSolver(5, 2, 1)
        aList = qd.get_steps()
        r1,r2 = qd.get_roots()
    
        mathText = []
        for i in aList:
            mathText.append(MathTex(i)) 

        for j in range(len(mathText)):
            if j > 6:
                if(j == len(mathText)-1):
                    mathText[j].set_color(RED)
                    self.play(Write(mathText[j], rate_func=rate_functions.ease_in_sine))
                    self.wait(0.5)
                    self.play(FadeOut(mathText[j]))
                    continue
                self.play(Write(mathText[j]))
                self.wait(0.5)
                self.play(FadeOut(mathText[j]))

            elif j == 6:
                self.play(
                    Transform(mathText[5][0], mathText[j]),
                    FadeOut(mathText[5][1:]),
                )
                self.wait(0.5)
                self.play(FadeOut(mathText[5][0]))

            elif j == 5:
                mathText[j].set_color(BLUE)
                self.play(Write(mathText[j]))
                self.play(FadeOut(*[mathText[c] for c in range(1, 5)]))
                self.wait(0.5)

            elif j < 5:
                if j == 4:
                    self.play(FadeOut(mathText[0]), run_time=0.5)
                    self.play(Write(mathText[j]))
                    self.wait(0.5)
                    self.play(mathText[j].animate.to_edge(LEFT))
                    self.play(*[mathText[k].animate.shift(UP * 0.8) for k in range(1,j+1)])
                    continue

                self.play(Write(mathText[j]))
                self.wait(0.5)
                self.play(mathText[j].animate.to_edge(LEFT))
                self.play(*[mathText[k].animate.shift(UP * 0.8) for k in range(j+1)])

        #Now onto Graph Creation, we already have methods in our quadratic class
        #that allows to do the creation here without delving into the logic or messing with it

        intro = Text("Onto the Graphical Representation")
        self.play(FadeIn(intro), run_time=1)
        self.wait(0.5)
        self.play(FadeOut(intro))

        x_r, y_r = qd.get_axis_ranges()
        axes = Axes(x_range=x_r,y_range=y_r, axis_config={"include_numbers":True,"include_tip":False}, x_length=12, y_length=6)
        axes.add_coordinates()
        self.play(GrowFromCenter(axes), run_time=2, rate_func=rate_functions.smooth)
        vx,vy = qd.get_vertex()

        if(qd.get_discriminant() > 0):

            graph = axes.plot(lambda x: qd.a * x**2 + qd.b * x + qd.c, x_range=[x_r[0], x_r[1]], color=PURPLE_A)
            self.play(Create(graph), run_time=4, rate_func=rate_functions.slow_into)

            dot1 = Dot(axes.c2p(r1, 0),  fill_opacity=0.8, fill_color=RED).scale(3)
            dot2 = Dot(axes.c2p(r2, 0),  fill_opacity=0.8, fill_color=RED).scale(3)
            self.play(GrowFromCenter(dot1), GrowFromCenter(dot2), run_time=2)
            
            if (qd.a > 0):
                label1 = MathTex(f"x1 = {r1}").next_to(dot1, LEFT + UP)
                label2 = MathTex(f"x2 = {r2}").next_to(dot2, RIGHT + UP)
            else:
                label1 = MathTex(f"x1 = {r1}").next_to(dot1, RIGHT + UP)
                label2 = MathTex(f"x2 = {r2}").next_to(dot2, LEFT + UP)

            self.play(Write(label1), Write(label2), run_time=2)
            self.wait(2) 

            dot3 = Dot(axes.c2p(vx, vy), fill_opacity=0.8, fill_color=ORANGE).scale(3)

            #if (qd.a > 0):
            vertex_label = MathTex(f"V = ({round(vx, 2)},{round(vy,2)})", font_size=36).move_to([-5, 3,0])
            #else: 
                #vertex_label = MathTex(f"V = ({round(vx, 2)},{round(vy,2)})", font_size=24).next_to(dot3, UP)

            self.play(GrowFromCenter(dot3), Write(vertex_label), run_time=2)
            self.wait(1)

        elif(qd.get_discriminant() == 0):

            graph = axes.plot(lambda x: qd.a * x**2 + qd.b * x + qd.c, x_range=[x_r[0], x_r[1]], color=PURPLE_A)
            self.play(Create(graph), run_time=4, rate_func=rate_functions.slow_into)

            dot1 = Dot(axes.c2p(r1, 0),  fill_opacity=0.8, fill_color=RED).scale(3)
            self.play(GrowFromCenter(dot1), run_time=2) 
            if (qd.a > 0):
                label1 = MathTex(f"x1 = {r1}").next_to(dot1,2 * DOWN)
            else:
                label1 = MathTex(f"x1 = {r1}").next_to(dot1,2 * UP)
            self.play(Write(label1), run_time=2)
            self.wait(2) 
            dot3 = Dot(axes.c2p(vx, vy), fill_opacity=0.8, fill_color=ORANGE).scale(3)

            #if (qd.a > 0):
            vertex_label = MathTex(f"V = ({round(vx, 2)},{round(vy,2)})", font_size=40).move_to([-5,3,0])
            #else: 
                #vertex_label = MathTex(f"V = ({round(vx, 2)},{round(vy,2)})", font_size=24).next_to(dot3, UP)

            self.play(GrowFromCenter(dot3), Write(vertex_label), run_time=2)
            self.wait(1)

        else:
            graph = axes.plot(lambda x: qd.a * x**2 + qd.b * x + qd.c, x_range=[x_r[0], x_r[1]], color=PURPLE_A)
            self.play(Create(graph), run_time=4, rate_func=rate_functions.slow_into)

            label = Text("As you can see,\nno roots exist that intersect\nthe x-axis", font_size=24)
            #label.to_corner(UL)

            dot3 = Dot(axes.c2p(vx, vy), fill_opacity=0.8, fill_color=ORANGE).scale(3)
            
            #if (qd.a > 0):
            vertex_label = MathTex(f"V = ({round(vx, 2)},{round(vy,2)})", font_size=40).move_to([-5,3,0])
            #else: 
                #vertex_label = MathTex(f"V = ({round(vx, 2)},{round(vy,2)})", font_size=24).next_to(dot3, UP)

            self.play(GrowFromCenter(dot3), Write(vertex_label), run_time=2)
            label.move_to(axes.c2p(vx, vy)+RIGHT*3)
            self.play(Write(label))
            self.wait(1)



            

