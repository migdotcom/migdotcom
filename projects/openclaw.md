[← Miguel Dominguez](https://github.com/migdotcom) / Technical notes

# Engineering with OpenClaw

I choose what the user should be able to do and what counts as a pass. Foreman Jacques coordinates the work. I make the final acceptance decision.

![Engineering with OpenClaw technical architecture](../architecture/openclaw.svg)

[Full size](../architecture/openclaw.svg) · [Editable draw.io](../architecture/openclaw.drawio) · [Original visual guide](../diagrams/openclaw.svg)

Coder 1 and Coder 2 can split independent tasks or challenge each other’s implementations. Coder 3 handles UI work. For code changes, separate Git worktrees isolate edits until review. The diagram shows the working model, not a claim that every task needs three agents.

## What passing tests missed

For this portfolio, two workers independently drafted a distillation example and a warehouse benchmark. Another reviewed the referee demo design. The first distillation draft passed a numerical gradient check but projected the **teacher** into a smaller space. The experiment I wanted to explain projects the **student** toward the teacher.

Both operations can produce decreasing loss. Checking only that number would have let the wrong explanation through. During integration we corrected the direction, then checked the gradients again.

[Inspect the example](../examples/birdclef.py): the synthetic student starts with two features. Its projection produces three values for comparison with the three teacher features. The script checks each gradient against a finite difference and checks all three losses decrease.

This is a review example, not a productivity benchmark. The acceptance criterion was that the code explain the same operation as the [training diagram](../diagrams/birdclef.svg).
