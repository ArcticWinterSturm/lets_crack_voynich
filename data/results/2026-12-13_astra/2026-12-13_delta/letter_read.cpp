// Decode the single most probable path under a previously fitted physical model.
#define LETTER_LIBRARY
#include "letter.cpp"
#include <sstream>

struct Back {
    int pos=-1, state=-1, prev=-1, move=-1;
};
struct Cell {
    double value=-INFINITY;
    Back prev;
    void put(double candidate,Back from) {
        if(candidate>value) {
            value=candidate;
            prev=from;
        }
    }
};

struct Decoder: Reader {
    Decoder(const string &language_file, const string &path):Reader(language_file,false) {
        ifstream file(path);
        string line,name,kind;
        while(getline(file,line)) {
            istringstream row(line);
            row>>kind;
            if(kind=="round"){
                int iteration,a,b;
                double x,y;
                row>>iteration>>a>>x>>b>>y>>noise>>name;
            }
            if(kind=="local") {
                for(double &v:copies) row>>v;
                assert(row);
            }
            if(kind=="copies") {
                for(double &v:theta) row>>v;
                assert(row);
                update_copies();
            }
        }
        assert(name.size()==17 && noise>0 && noise<1);
        for(int i=0;i<17;i++) {
            key[i]=letters.find(name[i]);
            assert(key[i]>=0 && key[i]<17);
        }
    }

    void decode(const Row &row,int index) {
        int l=row.x.size();
        vector<array<Cell,18>> dp(n*l);
        for(int s=0;s<n;s++) dp[s][17].value=-log2(n);
        Cell last;
        for(int i=0;i<l;i++) {
            auto *v=&dp[i*n];
            Cell escape;
            double penalty=log2(noise*base[int(row.x[i])]/n);
            for(int s=0;s<n;s++) for(int p=0;p<18;p++)
                escape.put(v[s][p].value+penalty,{i,s,p,-1});
            if(i+1==l) last.put(escape.value,escape.prev);
            else for(int s=0;s<n;s++) dp[(i+1)*n+s][17]=escape;
            for(auto ids:row.hits[i]) for(int j:*ids) {
                auto &e=edges[j];
                int k=min(l,i+int(e.word.size())), d=e.d%17;
                Cell &target=k==l?last:dp[k*n+e.b][d];
                double cost=log2((1.-noise)*copies[j]);
                for(int p=0;p<18;p++) {
                    double score=v[e.a][p].value+cost+bits[key[d]][key[p]];
                    target.put(score,{i,e.a,p,e.d});
                }
            }
        }
        string out;
        vector<int> moves;
        Back pos=last.prev;
        while(pos.pos>=0) {
            moves.push_back(pos.move);
            out+=pos.move<0?'.':letters[key[pos.move%17]];
            pos=dp[pos.pos*n+pos.state][pos.prev].prev;
        }
        reverse(out.begin(),out.end());
        reverse(moves.begin(),moves.end());
        cout<<index<<" "<<row.folio<<" "<<row.x<<" "<<out<<" "<<last.value;
        for(int d:moves) cout<<" "<<d;
        cout<<"\n";
    }
};
int main(int argc,char **argv){
    if(argc!=4){cerr<<"read model test_fold fit_output < graph\n";return 1;}
    Decoder d(argv[1],argv[3]);
    int test=stoi(argv[2]);
    for(int i=0;i<int(d.data.size());i++) if(d.data[i].fold==test) d.decode(d.data[i],i);
}
