/* Portable reference selector for block-aligned replay; no target-specific timing claims. */
#include <stddef.h>
#include <stdint.h>
#define BLOCK 32u
#define HISTORY 64u
#define CAP 16u
/* Positive weights and peaks; weights are not rounded outward in this prototype. */
unsigned select_replay(const double *weights, const double *peaks, double older_term, double tol, int *met, double *bound) {
    double total = older_term;
    for (int i=HISTORY-1;i>=(int)CAP;i--) total += weights[i]*peaks[i];
    double best=total; unsigned k=CAP;
    *met=total<=tol;
    if (*met) {
        for (int i=CAP-1;i>=0;i--) {
            double next=total+weights[i]*peaks[i];
            if (next>tol) break;
            total=next; k=(unsigned)i; best=total;
        }
    }
    *bound=best; return k*BLOCK;
}
/* Replay last k samples and produce the requested subsequent h outputs. */
void replay_f32(const float *b,const float *a,const float *x,unsigned k,unsigned h,float *out) {
    float z1=0.0f,z2=0.0f;
    for(unsigned i=0;i<k+h;i++) {
        float y=b[0]*x[i]+z1;
        z1=b[1]*x[i]-a[1]*y+z2;
        z2=b[2]*x[i]-a[2]*y;
        if(i>=k) out[i-k]=y;
    }
}
