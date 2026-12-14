# Programming Check-In: What Do You Know So Far?

**How to fill it out:**
- Write your answers in your own words, doesnt matter if they or right or not. This is to see what you know, any misconceptions you have, and see what you dont know
- Don't look anything up. "I'm not sure" or "I've heard of it but don't really get it" is a perfectly good answer.
- Small code examples are welcome
- Feel free to skip if you havent seen something at all.

---

## Part 1: The Basics

### 1. What is a program?
In your own words, what is a program, and what does a computer actually do when it "runs" one?

> 

### 2. Programming languages
What language(s) have you used so far? Why do you think there are so many different languages?

> Python | I think there are many languages because they are used for multiple different reasons. With my experience, C# was used mainly for the gaming industry. Javascript has things like react for UI building within web development. Many languages can be used to do the same thing, but there are some tools one language has that others don't 

### 3. Variables
What is a variable? Why would you want to use one? Give an example if you can.

> A variable is like a key where is stores values like strings, ints, equations and what not. Example would be cat =  "feline"

### 4. Data types
What are some different kinds of data a program can work with (for example, numbers or text)? Why does the type matter?

> Different kinds are strings (text), ints (numbers), and floats (decimals). They matter when it comes to dealing with something like math equations. You can't calculate 2 strings. You can convert them like is num = "4", you can then do something like num1 = int(num) which then turns the "4" to a 4 so you can then use it for things like equations

### 5. Printing and input
How do you make a program show something on the screen? How would you get information from the person using it?

> using print(). Not really sure what the last part is asking. inputs? 

### 6. Comments
What is a comment in code, and why would someone write one?

> by using "#" you would use commends to do things like TODO's, adding line comments on how a line funtions, or just explaining the though processes

---

## Part 2: Making Decisions and Repeating Things

### 7. If / else
What does an `if` statement do? Describe a real-life situation you could write as an if/else.

> If statemens are used when dealing with a multi scenerio problem. Example would be: if a person is thirsty then drink a liquid, else dont drink

### 8. Comparisons and logic
What's the difference between `=` and `==`? What do `and`, `or`, and `not` mean in code?

> "=" is when you want to assign a value to something. "==" is used when checking to see if something is the same as the thing it is checking. dog == dog type deal. and is used in something like an if statement. If x < y and a == b:. Its means something like both have to be true. or is either or. if x < y or a == b:. Not is explained as a boolean expression. Not = False

### 9. Loops
What is a loop, and why is it useful? Have you heard of different kinds of loops (like `for` and `while`)? How are they different?

> A loop is a type of code that can run through a list, dict, word/letter. It is useful if you are trying to look at a long list of items. Best wait I can explain for and while is For Loops are used if you know what the range of values you are checking is and while loop is used if the outcome is undefined. 

### 10. Infinite loops
What is an infinite loop, and how could one happen by accident?

> A loop with no ending. I think it happens if there is stopping value like a return, break, or continue. Seen mostly happen in while loops if there is no end result

---

## Part 3: Organizing Code

### 11. Functions
What is a function? Why not just write all the code in one long list?

> A function to my knowledge is a way to organize operations. You could write it all in one long list but you can reuse a function in other functions to cut down on repeated codes

### 12. Parameters and return values
When you call a function, what does it mean to pass something *into* it? What does it mean for a function to *return* something?

> within a function, you can pass something into it by setting a parameter. Usually it would be named similar to what you are bring in. Returning something in a function allows things like lists or outputs to be displayed. Without return, when it is called later outside the function, it will not be displayed

### 13. Scope
If you create a variable inside a function, can you use it outside that function? Why or why not?

> No you can not. Things can only be called into using parameters. Being honest, I am not sure why you can't. 

---

## Part 4: Working With Groups of Data

### 14. Lists / arrays
What is a list (or array)? How would you get the first item out of one? Why might the first item be at position `0` instead of `1`?

> A list is a collections of types like strings, ints, and floats (not confident in the answer). Within a list, you call it by its index position. 0 being the start seems silly but that is just how python has it. There must be a reason for it.

### 15. Looping over a list
How would you go through every item in a list and do something with each one?

> A list would use something like a for loop. For i in inputs or something. Can append to an empty list variable to use it later if you are sorting or something. 

### 16. Dictionaries / maps
What is a dictionary (also called a map or object)? How is it different from a list? When would you pick one over the other?

> Dicts are kinda like a list but it used with curly brackets {}. Dicts will have a key and then a value. Something like Burger: 4 (meaning $4). You can use dicts when you a key can instanly be assigned a value. Lists are good when dealing with standalone values like a number that isn't associated with something like burger. 

---

## Part 5: When Things Go Wrong

### 17. Errors
What's the difference between your code crashing with an error and your code running but giving the wrong answer?

> Code crashing would be something like a TypeError, KeyError, etc. Giving the wrong answer would be something wrong with the login in the code. if the expected output is 4 but got 23. Something like that

### 18. Reading error messages
When you get an error message, what do you usually do? What parts of the message are helpful?

> You can get one by having invalid syntax, improper indentions, etc. The parts that are helpful is the line that is throwing the error and the thing that is specific to the error. like print(show_menu(menu, 200)) The function is only calling for menu but is given 2 arguments

### 19. Debugging
Describe how you'd track down a bug. What tricks do you use (printing values, reading line by line, asking for help, etc.)?

> Usually when writing code, I would write a few lines and print off the expected values to see if it runs. If it doesn't work, would read back the line to see if in plain english, it makes sense. If it doesn't there is a good chance there is something wrong. For something out of my comfort zone, google is the first stop. If I can't explain the bug in google, AI. 

---

## Part 6: Tools of the Trade

### 20. The terminal
Have you used the terminal / command line? What is it for? Name any commands you know.

> Yes, use it maninly for manually running a program instead of the built in run function. 

### 21. Git
Have you heard of Git or GitHub? What problem do they solve? Do you know what a "commit" is?

> Yes, git is a program that is used for things like version control. Github is where you can store your saves. commit is a type of version control where you can write a few lines, commit and continue building the program and such

### 22. Your setup
What do you write your code in (an editor, a website, an app)? How do you run your code?

> Vscode, clicking the fancy run button

---

## Part 7: Bigger Picture

### 23. Something you've built
Describe something you've made so far, even if it's tiny. What was the hardest part?

> Built an ordering system, smaller things like rock paper scissors, and a good amount of smaller projects. Starting from a blank file forsure

### 24. What clicks and what doesn't
What part of programming feels easiest to you right now? What feels the most confusing?

> Easiest:
- Basic loops, explaining code outloud, itermedite use of if/elif/else, spotting a patter (if its already built)
Hardest: 
- What feels the most confusing is def funtions, test cases like using assert, when to use certain patterns, builtin's data shaping, reading

### 25. What's next
Is there something you want to build or learn next?

> An automation tool of some sort.
Want to learn classes, folder organization like splitting code in diffent files to call each other within. Learn to built form a blank file. 

---

