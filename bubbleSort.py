from manim import *

def bubbleSort(arr, arrSteps):
    n = len(arr)

    #traversing through all the elems
    for i in range(n):
        swapped = False

        for j in range(0,n-i-1):
            arrSteps.append(("compare", j, j+1))

            if(arr[j] > arr[j+1]):
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
                arrSteps.append(("swap", j, j+1))

        if(not swapped):
               break  
        arrSteps.append(("sorted", n-i-1))
    arrSteps.append(("done",))

def createArr(arr, arr_v):
     for i in range(len(arr)):
        result = VGroup()
        text = str(arr[i])
        text_r = Text(text)

        box = Rectangle(width=(12/len(arr)), height=1)
        box.set_fill(BLACK, opacity=0)

        if(i == 0):
            box.to_edge(LEFT)
        if(i != 0):
            box.move_to(arr_v[i-1].get_center() + [(12/len(arr)),0,0])

        text_r.move_to(box.get_center())
        result.add(box, text_r)
        arr_v.append(result)

class Bubble(Scene):
    def construct(self):
        arr = [0, 2, 3, 9, 10, 1, 3]
        arr_v = []
        createArr(arr, arr_v)
        self.play(*[Create(el) for el in arr_v])

        arrSteps = []
        bubbleSort(arr, arrSteps)
        a = 0
        
        compares = 0
        comp_text = Text(f"#Comparisons:" )
        comp_text_num = Text(str(compares))
        comp_text.to_edge(UR).shift(LEFT * 2)
        comp_text_num.next_to(comp_text, RIGHT, buff=0.5)
        self.play(Write(comp_text))

        for event in arrSteps:
            if event[0] == "compare":
                compares += 1
                comp_text_newNum = Text(str(compares)).next_to(comp_text, RIGHT, buff=0.5)
                self.play(comp_text_num.animate.become(comp_text_newNum))
                self.play(arr_v[event[1]].animate.set_color(RED),arr_v[event[2]].animate.set_color(RED), run_time=0.3)                
                self.play(arr_v[event[1]].animate.set_color(WHITE),arr_v[event[2]].animate.set_color(WHITE), run_time=0.3)                

            elif event[0] == "swap":
                a = 2 
                self.play(arr_v[event[1]].animate.move_to(arr_v[event[2]]),arr_v[event[2]].animate.move_to(arr_v[event[1]]), run_time=0.5)
                arr_v[event[1]],arr_v[event[2]] = arr_v[event[2]],arr_v[event[1]]

            elif event[0] == "sorted":
                self.play(arr_v[event[1]].animate.set_color(GREEN))

            elif event[0] == "done":
                #apparently we can set the entire VGroup's color so ima do that here
                self.play(*[element.animate.set_color(GREEN) for element in arr_v])