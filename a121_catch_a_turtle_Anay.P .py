import turtle as trtl
import random as rand

#-----game configuration----
# game variables 
point = trtl.Turtle()
score_writer = trtl.Turtle() 
wn = trtl.Screen()
wn.bgcolor("#33afff") 

trtl_color = "green"
trtl_size = 3
trtl_shape = "turtle"
score = 0
font_setup = ("arial", 20, "normal")
timer = 10         # Set your game duration here
counter_interval = 1000   # 1000 represents 1 second
timer_up = False
colors = ["red", "purple", "yellow", "orange"]

#-----initialize turtles-----
point.shape(trtl_shape)
point.shapesize(trtl_size)
point.fillcolor(trtl_color)
point.penup()

score_writer.hideturtle()
score_writer.penup()
score_writer.goto(-350, 250)
score_writer.write("Score: 0", font=font_setup)

counter = trtl.Turtle()
counter.hideturtle()
counter.penup()
counter.goto(250, 250)

#-----game functions--------
def countdown():
    global timer, timer_up
    counter.clear()
    if timer <= 0:
        counter.write("Time's Up", font=font_setup)
        timer_up = True  # Corrected from == to =
        point.hideturtle()
    else:
        counter.write("Timer: " + str(timer), font=font_setup)
        timer -= 1
        counter.getscreen().ontimer(countdown, counter_interval)

def change_positions():
    # Adjusted ranges to keep the turtle visible on most screens
    new_xpos = rand.randint(-300, 300)
    new_ypos = rand.randint(-250, 250)
    point.goto(new_xpos, new_ypos)

def point_clicked(x, y):
    # Only allow scoring if the timer hasn't run out
    if not timer_up:
        update_score()
        change_positions()
        stamp_color()
    else:
        point.hideturtle()

def update_score():
    global score
    score += 1
    score_writer.clear()
    score_writer.write("Score: " + str(score), font=font_setup)

def stamp_color():
    # Leaves a colored stamp behind before turning back to the main color
    stampcolor = rand.choice(colors)
    point.color(stampcolor)
    point.stamp()
    point.color(trtl_color)

#-----events----------------
point.onclick(point_clicked)
wn.ontimer(countdown, counter_interval) 
wn.mainloop()