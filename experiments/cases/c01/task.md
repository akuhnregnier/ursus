Feature request (from the project owner): add a filter op `degree` to the filter DSL, `{"op":"degree","min":N?,"max":N?}`,
keeping nodes whose total degree (incoming + outgoing edges, any edge type) is within the inclusive bounds; a missing
bound is unbounded. It should compose with and/or/not like every other op.
