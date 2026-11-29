# Growing Code — Journal

## Thoughts before starting the project

### Productivity and learning with AI

What got me thinking about this was the subject itself. 42 explicitly encourages us to use AI to become more productive, while also developing our own problem-solving skills and taking responsibility for the code we use.

This made me think about how I actually want to work with AI. As someone who is still learning software engineering, I find it difficult at times to separate being productive from actually making progress as a developer. With AI, I can finish projects much faster than before. But does that also mean I am learning faster?

Being able to generate software does not necessarily mean being able to understand, maintain or improve it. On the other hand, I don't think that learning everything manually just because experienced developers learned that way is necessarily the most efficient approach today.

I think this is something other developers are also trying to figure out, especially those who are learning to program at a time when AI can already do a lot of the work they are trying to learn.

What interests me is how I can use AI to develop my skills more efficiently rather than just becoming more efficient at producing code.

**I want to increase my productivity without sacrificing my learning.**

![Productivity and skill development when working with AI](docs/assets/ai-learning-goal.svg)

The graph represents what I want to achieve. It is not a measurement of how effective these approaches are. For me, the goal is to move towards higher productivity and skill development at the same time.

### How I want to approach this project

I think the way I use AI should depend on what I already know and what I am currently trying to learn.

If I am learning a new concept, I want to understand it and try applying it myself. If I can already solve a problem independently, I don't necessarily see a reason to do the same work manually every time.

While discussing this with AI, I developed an approach based on four different states:

- **Learning:** Understanding a new concept.
- **Practicing:** Applying what I learned on my own.
- **Reviewing:** Using AI to question my decisions, find mistakes and discover things I might have missed.
- **Delegating:** Letting AI handle tasks that I already know how to do independently, while still reviewing the result myself.

These states are not meant to apply to an entire project. They depend on the individual problem and my current understanding of it.

Another thing I noticed while programming is that AI sometimes interrupts my own thinking. When I ask what a function returns, for example, I might only need that information to continue with my own idea. Getting a solution or an alternative approach at that point can take away part of the thinking I was about to do myself.

I configured ChatGPT and OpenCode around this idea. I want AI to support my thought process rather than automatically take over the next step. I still want to make my own decisions and understand, question and test the code I use. AI can help me with that, but it doesn't replace learning from other developers either.

### What I want to find out

Growing Code is an introductory Python project, but for me it is also an opportunity to experiment with this way of learning.

I don't know yet whether this approach is the most efficient one or where exactly the line between useful delegation and skipping important learning experiences lies.

This is something I want to observe while working on the project and reflect on again once I have finished it.

## Reflection after completing the project

### How I actually used AI

Since Growing Code was an introduction to Python, my main focus was on learning the fundamentals of Python. The exercises themselves were relatively straightforward, especially with my previous experience in C, so AI was not needed to generate code for me.

However, I still tried to integrate AI into my learning process in a meaningful way and that is how I did it.

I mainly used AI as a mentor, which is something I had already been doing before this project. I asked questions about concepts and tools such as flake8, mypy, virtual environments and why they are useful in Python development.

What I found particularly interesting was understanding the differences between C and Python. Coming from C, I was used to having a compiler that could catch certain mistakes before executing my program. In Python, some of these mistakes only become apparent at runtime.

This helped me understand the purpose of type hints and static type checking with mypy. For example, Python itself does not prevent me from assigning a string to a variable annotated as an integer, but mypy can detect this inconsistency before I run the program.

Rather than just learning how to use these tools, I wanted to understand why they exist and what problems they solve.

### Reviewing my own code

Another way I used AI was to review my code after implementing and testing it myself.

In this project, AI was particularly useful for catching small mistakes such as typos that I had overlooked.

I also used these reviews to explore different ways of writing code. For example, in exercise 7, I was interested in how defensive programming could be applied by checking for an unsupported unit early and returning from the function before continuing with the remaining logic.

Although I did not adopt this alternative in my final implementation, I still found it valuable to understand the reasoning behind it.

I think a code review can be useful even when it does not result in changes to the code itself. Sometimes the value lies in discovering a different way of thinking about a problem.

### What I take away from this project

Looking back at the four states I described before starting the project, I spent most of my time learning, practicing and reviewing.

I learned new concepts with the help of AI, applied them independently and then used AI as an additional reviewer.

Delegating did not really play a role in this project. There were no particularly tedious or repetitive tasks that I felt were worth delegating, and I did not need AI-generated solutions.

This also means that Growing Code was not necessarily the right project to explore where the boundary between useful delegation and skipping important learning experiences lies.

What I did find was that AI can contribute to my development without writing any of the actual project code.

I still want to explore the delegation aspect in future projects, especially as the projects become larger and more complex.
