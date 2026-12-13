// Fit the circular order of a 17-letter alphabet from two-step increments.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
using namespace std;

using Key = array<int,17>;
constexpr char letters[]="abcdefghilmnorstu";
struct Search {
    double joint[17][17][17],observed[17][17];
    mt19937 rng{170057};
    Key best;
    double record=-1e30;

    Search(const string &path) {
        ifstream file(path);
        for(auto &x:joint)for(auto &y:x)for(double &z:y) { file>>z; assert(file && z>0); }
        double total=0;
        for(auto &x:observed)for(double &y:x) { cin>>y; assert(cin && y>=0); total+=y; }
        for(auto &x:observed)for(double &y:x) y/=total;
    }

    double score(const Key &key) const {
        // Marginalise the unknown starting place by summing over the centre letter.
        double prob[17][17]={};
        int order[51];
        for(int i=0;i<51;i++) order[i]=key[i%17];
        for(int j=17;j<34;j++) {
            for(int u=0;u<17;u++) {
                auto p=joint[order[j-u]][order[j]];
                for(int v=0;v<17;v++) prob[u][v]+=p[order[j+v]];
            }
        }
        double s=0;
        for(int u=0;u<17;u++)for(int v=0;v<17;v++) s+=observed[u][v]*log2(prob[u][v]*289);
        return s;
    }

    string spell(const Key &k) const {
        string out;
        for(int x:k)out+=letters[x];
        return out;
    }

    void run(int tries,int moves) {
        uniform_real_distribution<double> draw;
        for(int j=0;j<tries;j++) {
            Key a;
            iota(a.begin(),a.end(),0);
            shuffle(a.begin()+1,a.end(),rng);
            double here=score(a);
            for(int i=0;i<moves;i++) {
                double heat=.01*pow(.0005,double(i)/moves);
                int u=rng()%17,v=rng()%17;
                if(u==v) continue;
                swap(a[u],a[v]);
                double next=score(a);
                if(next>=here || next-here>heat*log(draw(rng))) here=next;
                else swap(a[u],a[v]);
            }
            for(;;) {
                int u=-1,v=-1;
                for(int x=0;x<17;x++)for(int y=0;y<x;y++) {
                    swap(a[x],a[y]);
                    double s=score(a);
                    if(s>here+1e-10) { here=s; u=x; v=y; }
                    swap(a[x],a[y]);
                }
                if(u<0)break;
                swap(a[u],a[v]);
            }
            if(here>record) { best=a; record=here; }
        }
        rotate(best.begin(),find(best.begin(),best.end(),0),best.end());
        cout<<spell(best)<<" "<<record<<"\n";
    }
};
int main(int argc,char **argv){
    if(argc!=4) return 1;
    Search search(argv[1]);
    search.run(stoi(argv[2]),stoi(argv[3]));
}
