/* One entry per off-mask. F must be off and x must be on.
   A subset sum at S includes F iff F is contained in S.
   Subtracting the same weight at F union {x} excludes S containing x. */
#include <stdint.h>
#include <string.h>
#define M 131072
#define W 8

void scan(int n, int h, const int32_t *offset, const uint8_t *steps,
          const int32_t *weights, const uint8_t *perm, const uint8_t *pop,
          int32_t *result) {
    int16_t score[M];
    int32_t off[1600], required[1600];
    memset(score, 0, sizeof score);
    for (int i = 0; i < n; ++i) {
        int f=0, r=0;
        for (int j=offset[i]; j<offset[i+1]; ++j) {
            const int v=perm[steps[j]];
            r+=v-h;
            if (r<0) r+=17;
            if (r>=17) r-=17;
            if (!r) f|=1<<v;
        }
        int x=1<<((h+17-r)%17);
        off[i]=f;
        required[i]=x;
        score[f]+=weights[i*W];
        score[f|x]-=weights[i*W];
    }
    for (int stride=1; stride<M; stride*=2)
        for (int base=0; base<M; base+=2*stride)
            for (int j=0; j<stride; ++j)
                score[base+stride+j]+=score[base+j];

    int best[4]={0,0,0,0};
    for (int s=1; s<M; ++s) {
        if (score[s]>score[best[3]] ||
            (score[s]==score[best[3]] && pop[s]<pop[best[3]])) best[3]=s;
        if (pop[s]<=2) {
            if (score[s]>score[best[2]] ||
                (score[s]==score[best[2]] && pop[s]<pop[best[2]])) best[2]=s;
            if (pop[s]<=1 && score[s]>score[best[1]]) best[1]=s;
        }
    }
    for (int k=0; k<4; ++k) {
        int32_t *row=result+k*(W+2);
        int mask=best[k];
        row[0]=mask;
        for (int i=0; i<n; ++i) {
            if (off[i]&required[i]) row[1]+=weights[i*W+2];
            if ((off[i]&mask)==off[i] && !(required[i]&mask))
                for (int j=0; j<W; ++j) row[2+j]+=weights[i*W+j];
        }
        if (row[2]!=score[mask]) row[2]=-1;
    }
}
