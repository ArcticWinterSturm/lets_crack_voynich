// Pair frequencies of consecutive displacements before assigning an alphabet.
#define LETTER_LIBRARY
#include "letter.cpp"

int main(int argc,char **argv){
    if(argc!=4) return 1;
    Reader r(argv[1],false);
    int fold=stoi(argv[2]), rounds=stoi(argv[3]);
    r.train_base(fold);
    cout<<setprecision(12);
    for(int it=0;it<=rounds;it++) {
        r.pairs=Table{};
        r.errors=0;
        double logp=0;
        int n=0;
        for(auto &row:r.data) if(row.fold!=fold) {
            logp+=r.score_letters(row,true);
            n+=row.x.size();
        }
        cerr<<it<<" "<<-logp/n<<" "<<r.noise<<endl;
        double total=0;
        for(int p=0;p<18;p++) {
            double sum=0;
            for(int d=0;d<17;d++) sum+=r.pairs[d][p];
            total+=sum;
            for(int d=0;d<17;d++) {
                r.source[d][p]=(r.pairs[d][p]+1)/(sum+17);
                if(it==rounds && p!=17)cout<<r.pairs[d][p]<<(d==16?'\n':' ');
            }
        }
        r.noise=(r.errors+1)/(r.errors+total+2);
    }
}
