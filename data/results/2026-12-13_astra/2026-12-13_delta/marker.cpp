// Compare the two interior blocks of each line under each possible offset.
#define LETTER_LIBRARY
#include "letter.cpp"

int main(){
    Reader r("latin17",false);
    r.noise=.45;
    for(int j=0;j<r.m;j++) r.prob[j]=(1-r.noise)*r.copies[j]/17;
    double freq[3][2][128]={};
    for(auto &group:freq) for(auto &fold:group)
        for(char c:string("abcdefghijklmnopqrstuvwxyzN")) fold[int(c)]=1.;
    for(auto &row:r.data) for(char c:row.x) freq[row.folio][1-row.fold][int(c)]++;
    for(auto &group:freq) for(auto &fold:group) {
        double n=accumulate(begin(fold),end(fold),0.);
        for(double &v:fold) v/=n;
    }
    cout<<setprecision(12);
    for(auto &row:r.data) {
        auto &base=freq[row.folio][row.fold];
        copy(begin(base),end(base),r.base.begin());
        r.reset=false;
        double physical=r.score(row,false);
        r.reset=true;
        cout<<physical<<" "<<r.score(row,false)<<"\n";
    }
}
