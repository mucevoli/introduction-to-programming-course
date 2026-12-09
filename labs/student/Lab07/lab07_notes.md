# Lab 07 notes

## In class

Our plan in plain language

- 

My prediction from the POMM time series

- East change and evidence
- North change and evidence

My calculation

- Dates used
- East change in mm
- North change in mm
- How I checked the result

## At home · The full POMM record

I dowloaded the file using curl. I opened the documentation for pr.read_fwf() and added the arguments I think correctly, then proceeded to realise I opened vs code wrongly somehow and it was not using the space-programming environemnt. I cried a bit, then spent 30 minutes trying to open it the correct way with the support of gemini, I succeded eventually. I still don't know what I'm doing and how to test anything because trying to make a test.py file which contains import long_record.py and running read_tenv3(INPUT_PATH) says that read_tenv3 is not defined. I cried a bit more and gave the definition of read_tenv3() and the notes from LAB07.md to gemini.

at least I believe I understand it now, and I was not that far of from I was supposed to. What was misleading for me is that in the return there was the some DataFrame(), but I think its ok with positions. 

I tried hard to complete D2 myself, but alas, I dont know whats iloc, why its there, and perhpas i dont understand english.

AFTER HELP FROM LLM:
so i mixed up the reference date with reference row, did not understand what pd.Timestamp does. I maybe kinda understand it now?

Sometime before I had set up the test for read_tenv3 and it works i think


How closely do the two estimates agree? If they differ, what do the source rows show?

I think they agree

Optional, 0 points. When does rapid motion after the earthquake become hard to distinguish from the later trend?

I have no clue what I did here. An LLM solved this lab. Admittedly II'm writing this an hour before lab08 begins, so I asked for this myself. If anything useful is to come out of this I would say it'd be much easier to complete the task if part of it was to go through every relevant function we've used somewhere in a playground folder, where the functions can be tested seperetely. I could have done it myself of course, but I think It'd be nice.