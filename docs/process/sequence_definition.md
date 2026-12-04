# Aerobatic Sequence Definition

Scoring a flight automatically needs a computer model of the sequence and of the judging criteria that apply to it. Each manoeuvre in a schedule is stored as a manoeuvre definition. The definition describes the manoeuvre's elements and parameters, and holds the downgrades for the category's rules.

## Principal Elements

An aerobatic manoeuvre is formed from a group of principal elements flown one after another. A principal element is a basic building block. The element types are:

- line (including rolls on a line)
- loop
- snap
- spin
- stall turn
- tail slide

Tail slides are supported in the element model, in the definition builders and in the OLAN parser. Each element has parameters that scale it or change its geometry. For example, a line has a length, a speed and a roll angle to integrate along its length.

![Line 1](line_1.png) ![line_2](line_2.png) ![loop_1](loop_1.png) ![loop_2](loop_2.png) ![loop_3](loop_3.png) ![snap_1](snap_1.png) ![spin_1](spin_1.png) ![stallturn_1](stallturn_1.png)

From the definition, FCScore generates template flight data for the manoeuvre. The definition also creates all the downgrades that apply to the manoeuvre under the rules of the category. The template is what the flown manoeuvre is compared with, and it is the basis of the [element alignment](segmentation.md).

A definition can hold several options (for example alternative ways of flying a manoeuvre) and combinations, such as roll direction choices. Which option and combination you flew is worked out from your flight data when it is analysed.

## Creating Sequences

Schedules are created and edited in the client; see [Schedules](../instructions/schedules/index.md). Figures come from four sources:

- **OLAN.** An [OLAN](https://openaero.net/doc/language.html) string from OpenAero is read on the analysis server by PyOlan, the Python OLAN parser. PyOlan interprets each figure as loops, lines, spins, stall turns and tail slides, plus snaps and rolls, and it is checked against OpenAero's own figure catalogue. It links the sizes the rules say must match as comparison parameters and the roll directions the pilot may choose as combinations. Figures without an Aresti number (OpenAero's Family 0) are refused. A small set of OpenAero's renderer-only inverted variants is deliberately not parsed.
- **The F3A unknown catalogue.** Each catalogue figure is stored with its definition, its possible entry and exit heights and its drawings.
- **Aresti JSON.** A schedule exported from FC Score.
- **By hand.** Elements and parameters are added one at a time in the editor.

In each case the rule set's builder turns the figure into a manoeuvre definition, using the rule set's default sizes and speeds. [How a Manoeuvre is Defined](../instructions/schedules/definitions.md) explains the settings, and [Figure Heights and Sequence Layout](../instructions/schedules/layout.md) explains how a sequence is fitted into the box.

When a schedule is saved, the definitions are stored with the alignment models built from them. A stored schedule keeps the definitions it was saved with until it is built again, so its flights score the same when the builders change.
