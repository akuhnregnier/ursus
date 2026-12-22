# U1 worklog

- API-MPCOPY / DEC-MPCOPY-SLOTS: the mode value `replace` gives a StrEnum member that shadows `str.replace`, and mypy rejects it. Source: repository mypy check. Action: kept the specified name and added `# type: ignore[assignment]`. Minor.
- MPCOPY: the feature also contains MPCOPY-09 and DEC-MPCOPY-EVENT (notification). The U1 title and brief do not include them. Source: graph (`ursus show MPCOPY`). Action: did not implement them; assumed a later unit does. A copy publishes no event now. Minor.
