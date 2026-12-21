[← Miguel Dominguez](https://github.com/migdotcom) / Technical notes

# Warehouse slotting optimizer

A good location for one product can make other orders slower. I separate the ranking of promising moves from the simulation that estimates their effect on a complete set of orders.

![Warehouse slotting optimizer technical architecture](../architecture/warehouse.svg)

[Full size](../architecture/warehouse.svg) · [Editable draw.io](../architecture/warehouse.drawio) · [Original visual guide](../diagrams/warehouse.svg)

## When is a move worth making?

The engine considers a joint assignment for an empty warehouse, individual moves for an existing layout, or a sequence where one move changes the choices available next. Estimated savings come from comparing layouts, not from the model score.

**Public exercise, private implementation.** The [two-slot example](../examples/slotting.py) uses invented distances and orders, not operational records or the production model. Run `python3 slotting.py` with the standard library.

Suppose apples sit one unit from dispatch and bananas sit five units away. Swapping them costs eight units once. Each trip picks one item.

| Order mix | Keep | Swap, including relocation | Decision |
| --- | ---: | ---: | --- |
| 4 apples, 1 banana | 9 | 21 + 8 = 29 | Keep |
| 1 apple, 4 bananas | 21 | 9 + 8 = 17 | Swap |
| 1 apple, 3 bananas | 16 | 8 + 8 = 16 | Keep on a tie |

The third case matters: a shorter picking route alone would suggest moving stock. Once the cost of moving it is included, the improvement disappears.
