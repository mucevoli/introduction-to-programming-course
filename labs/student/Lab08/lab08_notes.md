# Lab 08 notes

## In class

- POMM arrow direction and the signs that support it

I checked it against the graphs from lab07, the change in north was positive, in east was negative, and the vecttor ddirectioin matches that

- How I checked the station location match
I looked at the stations.csv file, the coordinates match, at least with an accuracy that can be verrified with naked eye, which is good enough for me in this case

- CAND's missing comparison date and how the map shows it
there is a hollow circle there

## Homework

At the start I must finished what we haven't had time for in class, so I played with parsing arguments from terminal in the tests folder. I read the documentation, and almost got seduced by AI, but managed to get a small test_parsing.py file working without LLM's help. I relied on map_offsets.py code and the documentation a little bit.

MY PREDICTION FOR 
python map_offsets.py --output-dir results/class_check

there is no class_check directory as of now. Given the line:
    output_dir.mkdir(parents=True, exist_ok=True)
I think it will be created. And then the output will be created in this folder.

Instead it has created a seperate folder. It was because I was running the code from introduction-to-programming, not from the lab08 folder. I resolved it with the help of an LLM.

### D. Fault trace

noting down that I think something is happening to my libraries/packages. There does not seem to be a .sort_values() function, even though we've used it in lab07. Similarly, I cannot seem to be able to give linewidth= and zorder=0 arguments to plt.plot, they are grey inside the parenthesis, not highlighted like any other receognised arguments. Color is recognised and highlighted.

a short chat with gemini and 45 minutes later everything works.

- What could appear if I plotted all fault rows as one line

they would overlap, zigzag around possibly, as far as we know, the verticies could have been arranged randomly, and a mess could show

- Two stations near the fault, their signed offsets, and how their directions compare

MIDA,22.872000,-45.379000
POMM,-37.706000,10.535000

on the opposite side of the fault, move in roughly opposite directions. POMM northwest, MIDA southeast.

### E. Date arguments

- One error I got from a date test and what caused it

usage: map_offsets.py [-h] [--show-saf] [--output-dir OUTPUT_DIR] [--before BEFORE] [--after AFTER]
map_offsets.py: error: --before must be earlier than --after.

usage: map_offsets.py [-h] [--show-saf] [--output-dir OUTPUT_DIR] [--before BEFORE] [--after AFTER]
map_offsets.py: error: --before must be earlier than --after.

in the first case it is the predicted swap of before and after date which the programm kindly warns us about, in the second the date management library recognised an invalid date and also informed us about it.

### F. Compare the runs

the dates are being shown correctly, CAND was not displayed in the first run, but was in the second that is because...

| Run | Usable offsets | POMM East (mm) | POMM North (mm) | CAND status |
|---|---:|---:|---:|---|
| later | all| -50.581000|23.194000 |comp. unav. |
| standard |all without CAND | -37.706000| 10.535000| ok|

- Change in POMM's signed offsets and what happened to the arrow length

the signs dont change, but the values do, the arrow length clearly increases in later

- Which CAND observations explain its status in each run

there is no record of the position of CAND on 29th

- Extra period of motion included in the later comparison

the before day is the same, the after day is 5 or 6 
