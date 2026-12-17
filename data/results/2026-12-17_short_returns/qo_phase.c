/* Score the cyclic residue invariant for both reset schedules.
   Each output row counts candidate anchors and short returns by
   the starting residue that would put that anchor at outer 53. */
#include <stdint.h>

void score(int n, int trials, const uint8_t *input, const uint8_t *starts,
           const uint8_t *eligible, const uint8_t *short_hit,
           const uint8_t *values, int32_t *output) {
    for (int j = 0; j < trials; ++j) {
        const uint8_t *w = values + 17 * j;
        int32_t *row = output + 68 * j;
        int continuous = 0, reset = 0;
        for (int i = 0; i < n; ++i) {
            if (starts[i]) reset = 0;
            const int v = w[input[i]];
            continuous += v;
            reset += v;
            if (continuous >= 17) continuous -= 17;
            if (reset >= 17) reset -= 17;
            if (!eligible[i]) continue;
            row[continuous]++;
            row[34 + reset]++;
            if (short_hit[i]) {
                row[17 + continuous]++;
                row[51 + reset]++;
            }
        }
    }
}
