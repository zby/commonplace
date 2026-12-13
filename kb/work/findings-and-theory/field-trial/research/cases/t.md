# T · Cost/benefit investigation, first design choice

The investigation reports that Rust embeds a string without interpreting its contents. The same text could be read from files. The authorship and update cost includes rebuilding to change the shipped base. The project need not have the instructions directory installed, which is an operational convenience. The text still needs interpretation. The investigation also reports a project file can be merged with the embedded text at runtime.

Adapted from the first investigation in `decapod-investigation-prompt2.md` at `f35a218e4`. This is a report of what the investigator found, not a new inspection of Decapod.
