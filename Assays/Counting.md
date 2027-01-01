# Who counted the events?

[Assay index](README.md) · [Encoder check](seven_bit_state_bounds.py) · [Changing the observer](LoadContrast.md)

A zero is an event. Silence has no assigned value. Consider three histories at the input of a receiver.

| Arrival | Final counts of zeros and ones | Is order resolved? |
|---|---|---|
| 0 then 1 | (1, 1) | Yes |
| 1 then 0 | (1, 1) | Yes |
| Both at the same instant | (1, 1) | No earlier event exists |

If we only request totals, these three histories admit one answer. To report the history from final state alone, the receiver needs at least three distinguishable states. If its input device serializes the third case into the first with no trace of the difference, extra memory downstream cannot help. Two events within one sampling interval may still be ordered. A model with a third symbol for simultaneity must explain which measurement supplies it.

## What does a clock save?

Assume events have already been individuated and delivered. The deterministic counter must give both totals after any prefix of length at most $N$, including the empty one. Its reader may or may not receive the current event count $t$ from outside. A clock tick is equivalent to this count only under an explicit timing assumption.

| Information supplied to the reader | Minimum number of internal states | At $N=14$ |
|---|---:|---:|
| Current event count $t$ | $N+1$ | 15 states, 4 bits |
| No count or equivalent information | $(N+1)(N+2)/2$ | 120 states, 7 bits |

With $t$, store the number of ones. The reader subtracts to get the zeros. At length $N$ all $N+1$ possible answers must still be distinguishable. Without $t$, each nonnegative count pair with sum at most $N$ needs a distinct state. Storing the pair attains the bound. These are bounds on state, with fixed logic free.

## A seven-bit output that takes twelve bits on the way

A different experiment uses a fixed 14-bit to seven-bit encoder. It assigns each word to the first nearest member of an ordered set of 128 binary words. The [implementation](seven_bit_state_bounds.py) gives the construction and tie convention. It credits [Mahdavifar and Beirami](https://arxiv.org/abs/2609.26444) for the problem and eight-bit construction and [the seven-bit research log](https://www.gokhanmergen.com/agentic-information-theory/problems/courtade-kumar-multibit-threshold.html) for the encoder used here.

Supply position for free, choose an input order beforehand, read once and retain the label until the end. For every prefix, tabulate its final label for every suffix. Two prefixes at the same position can share a state exactly when their tables agree. Different tables exhibit a distinguishing suffix. Equal tables remain equivalent after the same next input.

The verifier tests all 91 choices of the last two coordinates. After 12 inputs there are between 2,952 and 3,224 distinct tables, regardless of the fixed order. That already requires 12 bits. With one input left there are at most 1,654 tables. Earlier stages through 11 inputs have at most 2,048 prefixes. The exact peak is therefore 12 bits. An explicit machine also passes all 16,384 inputs.

For $m$ independent blocks with all labels retained, the peak is $7m+5$ bits. Run blocks serially for the upper bound. In any fixed interleaving, when the last block reaches 12 inputs, every other block has at least 128 possible residual tables. Their counts multiply because the remaining inputs can be chosen independently.

A separate check asks how informative the output is about a uniformly random input after independent bit flips with probability $499/1000$. The label has about 0.288% more mutual information with the noisy word than seven copied coordinates. A rational bound certifies the sign. Both values are tiny, about $0.000020$ bits each. This comparison establishes no optimality across encoders.

```sh
python3 Assays/seven_bit_state_bounds.py
```

## What to try next

Remove the free position input from the encoder. Specify exactly when it may be queried and which signal, if any, announces the end. Can two residual computations at different positions now share a state? Separately, build a receiver that preserves simultaneous arrival and name the first physical record that distinguishes it. Compare the [four-reading test](LoadContrast.md#what-any-offset-invariant-calculation-can-use), where removing one observation makes every invariant constant.
