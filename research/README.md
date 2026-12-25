# Working code

The simulations as they were written on the night, mostly by AI assistants working to a deadline. They are here to show the process, not as finished tools: some need `numpy` or `scipy`, some load files that were not kept, and names are short.

For clean, runnable versions, see the `analysis.py` files in `days/` and `bonus/`.

The general method was the same each time:

1. Sample how AI tools and people answer the puzzle, first try and after pushing them.
2. Turn those answers into a simulated room, with several mixes of player types.
3. Search for the answer that scores best across all the mixes.
4. Compare with the real room afterwards. The gap is usually in step 2.
