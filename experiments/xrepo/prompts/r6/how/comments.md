## How these files work

One file per area, one section per rule or behaviour. This is how to read and change them.

- What holds for the whole product is in [[general]]. Read that one and the file of your area, then search the others for the words of your task: a rule stands once, in the area where it was made, and `Applies to` says where else it holds.
- A section is a heading and a few sentences, the first paragraph with at most 250 characters. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change a section where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other sections may refer to the one you change.
- Links look like this: `[[file#Heading#Subheading]]`, with the headings from the top of the file.
- A comment `# @lat: [[file#Heading]]` at a test ties it to the section that it proves. Every new section has one. Many older sections have none yet.

CI checks that links and comments lead to sections that exist.
