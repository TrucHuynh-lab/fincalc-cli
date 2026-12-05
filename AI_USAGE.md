
# AI Usage Disclosure

## AI Tools Used

I used ChatGPT as an AI programming assistant throughout
the development of FinCalc CLI.

ChatGPT provided guidance on project planning, environment
configuration, Python implementation, automated testing,
GitHub Actions, troubleshooting, and documentation.

## Project Planning

I provided the final assessment requirements to ChatGPT
and discussed several possible project ideas.

As a finance student, I decided to develop a financial
calculator because it connects my academic interests
with the programming concepts covered in IS4010.

ChatGPT suggested the initial project structure and helped
define a manageable scope consisting of five financial
calculation functions.

## Code Development

ChatGPT generated the initial implementation of the
financial calculation functions in calculations.py and
the interactive command-line interface in main.py.

The generated code included financial formulas, type hints,
docstrings, input validation, and exception handling.

I created the project files locally, entered the code in
Visual Studio Code, executed the application, and managed
the Git commits and pushes to GitHub.

The project was developed in separate stages rather than
being uploaded as one completed repository.

## Testing

ChatGPT generated an automated pytest suite consisting
of financial calculation tests and CLI interaction tests.

The tests cover normal calculations, zero-interest loans,
negative returns, invalid inputs, and menu behavior.

The financial formulas are related to concepts I have
studied in finance, which gave me a basis for evaluating
whether the calculations were reasonable.

The tests were run locally, and the GitHub Actions workflow
was configured to execute them automatically.

## Troubleshooting and Limitations of AI

One issue occurred when I attempted to create the public
GitHub repository. GitHub initially returned a generic
repository creation error.

ChatGPT suggested troubleshooting steps and explained how
local development could continue even if the remote
repository was temporarily unavailable. The repository was
subsequently created successfully.

Another issue occurred when activating the Python virtual
environment. I accidentally pasted the PowerShell command
twice on the same line.

ChatGPT identified the duplicated command from a screenshot
and provided the corrected command.

During development, ChatGPT also pointed out that Git was
detecting thousands of virtual environment files before
the .gitignore file was configured. Adding the appropriate
ignore rules resolved this issue.

These examples demonstrate how AI assisted with identifying
and resolving development problems.

However, AI-generated code and predicted test results
should not be treated as verified simply because they
appear reasonable. ChatGPT could not directly observe every
command or independently verify every result on my computer.

The local test suite and GitHub Actions were therefore
important verification mechanisms.

## Documentation and Continuous Integration

ChatGPT generated the initial GitHub Actions configuration
and assisted in drafting README.md, AGENTS.md, and this
AI usage disclosure.
I created the workflow file, committed it to the repository,
and verified that the GitHub Actions workflow completed
successfully.

## What I Would Do Differently

In a future project, I would write more tests independently
before asking AI to generate the implementation.

I would also compare more financial calculation results
against independent calculations in Excel or a financial
calculator rather than relying primarily on AI-generated
expected values.

Another improvement would be to request smaller code
segments so that I could review each function in more
detail before integrating it.

## Reflection

AI helped reduce the time required to organize the project,
write repetitive code, and troubleshoot unfamiliar errors.

However, successful software development still requires
understanding the problem, validating assumptions, testing
the implementation, and taking responsibility for the
final result.

This project helped me connect financial knowledge with
software development while practicing version control,
automated testing, documentation, and continuous integration.
