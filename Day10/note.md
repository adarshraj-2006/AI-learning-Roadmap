## Probability  — Practical Lesson

Probability measures how likely an event is to happen.

## Distributions
A probability distribution describes the possible outcomes of an experiment and their probabilities.

## Sampling
Sampling means selecting random values from a population or possible outcomes.

plt.bar(x, estimated, label="Estimated Probability")
                x contains the categories for the X-axis.
                estimated contains the heights of the bars.
                label provides a name for the chart in the legend.


plt.axhline(0.5, color="red", label="Expected Probability")
                axhline() draws a horizontal line.
                0.5 specifies its Y-axis position.
                color="red" makes it red.
                label identifies the line.


plt.legend()
plt.grid(axis="y")
plt.show()
                    plt.legend() displays the labels of the bars and red line.
                    plt.grid(axis="y") adds horizontal grid lines only.
                    plt.show() displays the completed graph.



Naive Bayes: Uses probability to classify data.
Random Forest: Uses randomized sampling to build decision trees.
Generative AI: Uses probability distributions to generate tokens.
Reinforcement Learning: Uses probabilities to model uncertain outcomes.