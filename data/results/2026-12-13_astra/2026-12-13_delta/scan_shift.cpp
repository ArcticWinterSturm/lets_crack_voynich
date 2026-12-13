// Rank physical offsets before any proposed plaintext mapping.
#define LETTER_LIBRARY
#include "letter.cpp"

int main(int argc,char **argv){
    if(argc!=4){cerr<<"scan index stride first_row < graph\n";return 1;}
    int index=stoi(argv[1]),stride=stoi(argv[2]),offset=stoi(argv[3]);
    Reader r("latin17",false);
    cout<<setprecision(12);
    for(double eps:{.10,.45}) {
        r.noise=eps;
        for(int j=0;j<r.m;j++) r.prob[j]=(1-eps)*r.copies[j]/17;
        for(int f=0;f<2;f++) {
            vector<vector<double>> training(6,vector<double>(128));
            vector<int> size(6);
            vector<double> physical(6),reset(6);
            for(auto &freq:training) for(char c:string("abcdefghijklmnopqrstuvwxyzN")) freq[int(c)]=1.;
            for(auto &row:r.data) if(row.fold!=f)
                for(char c:row.x) training[row.folio][int(c)]++;
            for(auto &freq:training) {
                double den=accumulate(freq.begin(),freq.end(),0.);
                for(double &w:freq) w/=den;
            }
            vector<int> pos(6);
            for(auto &row:r.data) {
                int j=row.folio;
                int sub=pos[j]++%stride;
                if(offset<0 ? (j>=3 || sub==0) : sub!=offset)continue;
                if(row.fold!=f)continue;
                r.base=training[j];
                size[j]+=row.x.size();
                r.reset=false;
                physical[j]+=r.score(row,false);
                r.reset=true;
                reset[j]+=r.score(row,false);
            }
            for(int j=0;j<6;j++)
                cout<<index<<" "<<eps<<" "<<f<<" "<<j<<" "<<size[j]<<" "<<physical[j]<<" "<<reset[j]<<"\n";
        }
    }
}
