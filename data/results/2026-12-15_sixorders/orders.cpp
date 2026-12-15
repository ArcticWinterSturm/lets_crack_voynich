// Use the I529 solver unchanged. Replace only the test on successive landings.
#include "../2026-12-15_g9control/qwindow.cpp"

extern "C" void assess(const char* cycle, const char* words, int n, unsigned char* out){
    memo.clear();
    scores.clear();
    int next[4]{};
    for(int i=0;i<4;i++) next[cycle[i]-'1']=cycle[(i+1)%4]-'1';
    for(int d=0;d<68;d++){
        allowed[d]=0;
        for(int x=0;x<68;x++)
            if((x+d)%68/17==next[x/17]) allowed[d]|=P(1)<<x;
    }
    for(int i=0;i<n;i++) out[i]=evaluate(string(words+7*i,7));
}
