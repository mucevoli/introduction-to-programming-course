# Lab 06 notes

Name: Mikołaj Bartnikowski

## Class

Command used to execute the script: python scene_reporty.py

Two report rows I checked against the rules: A and B

Observed counts at a limit of 20: 5,1,2

My explanation of one loop, return, or repeated record decision:
i like
counts[result["status"]] += 1 
in the loop, because its a one liner which does a lot: for every results it uses dictonary form to look up its status, find/compares its status to the statuses which we should count and updates the coutner

Both records labeled A appeared, because we did not filter them out. It just goes through every reecord in the list.

Agreed stopping point, if setup or time prevented completion:

## At home

Predicted selected labels and sizes at an individual limit of 250 MB, before running:

prediction and output matched

Observed saved rows, and any explanation of a mismatch:

h1, h3, h1

Prediction and observed result at 100 MB:

just h1, but the second one, because the first one is above a 100

One suggestion I accepted or changed and the example that checked it, or my own check if I used no LLM:

I did use an llm to check my function, because it did not work when i tested it it saved NaN, turned out you cannot put a ":" in the string name of the saved inputs in the dictonary... I mean like {"name: ": "value"}. Changed it to {"name": "value"} and it worked. I think it has to do with how pandas deals with converting dictonaries to files and vice versa
