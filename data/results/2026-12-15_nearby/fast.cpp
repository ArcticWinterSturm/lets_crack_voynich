// Compute the same weighted probabilities as Predictor.score without
// allocating a samples x targets x sources array in each simulation.
#include <cmath>
#include <cstdlib>
extern "C" void scores(int rows,int tokens,int targets,const double* y,
                       const long* positions,int lines,const long* line,
                       const long* ids,const double* mask,const double* kernel,double* out) {
    for (int r=0;r<rows;++r) {
        const auto* pos=positions+lines*r;
        const auto* labels=y+tokens*r;
        double gain=0;
        for (int i=0;i<targets;++i) {
            const long center=pos[line[ids[i]]];
            const auto* source=mask+i*tokens;
            double count=0,total=0,k=0,n=0;
            for (int j=0;j<tokens;++j) {
                if (!source[j]) continue;
                double w=kernel[std::abs(center-pos[line[j]])];
                count+=w*labels[j];
                total+=w;
                k+=labels[j];
                ++n;
            }
            double p=(k+.5)/(n+1), b=.75*p+.25*(count+4*p)/(total+4);
            gain+=std::log2(labels[ids[i]]>0 ? b/p : (1-b)/(1-p));
        }
        out[r]=gain;
    }
}
