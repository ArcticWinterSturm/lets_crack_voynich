// Predict and decode when the absolute spoke, modulo 17, is the input.
// Starting phase is integrated out separately after every escape.
#define LETTER_LIBRARY
#include "letter.cpp"

struct Link {
    short i=-1,s=-1,p=-1;
};
struct Cell {
    double sum=0,best=0;
    Link from;
    void receive(double z,double m,int i,int s,int p) {
        sum+=z;
        if(m>best) {
            best=m;
            from={short(i),short(s),short(p)};
        }
    }
};

struct Absolute:Reader {
    vector<array<Cell,18>> table;
    double trans[17][18][17]{};

    Absolute(const string &path,const string &alphabet,double noise):Reader(path,false){
        this->noise=noise;
        bool uniform=alphabet=="-";
        for(int p=0;p<17;p++) {
            key[p]=uniform?p:letters.find(alphabet.at(p));
            assert(key[p]>=0 && key[p]<17);
        }
        for(int d=0;d<17;d++) for(int x=0;x<17;x++){
            int p=(x+17-d)%17;
            trans[d][p][x]=uniform?1./17:language[key[x]][key[p]];
            trans[d][17][x]=(uniform?1./17:language[key[x]][17])/17;
        }
    }

    pair<double,string> predict(const Row &row) {
        int l=row.x.size();
        assert(l<32000 && n<32000);
        table.assign(n*(l+1),{});
        for(int s=0;s<n;s++) table[s][17].sum=table[s][17].best=1./n;
        for(int i=0;i<l;i++) {
            auto *v=&table[i*n];
            Cell escape;
            double eprob=noise*base[int(row.x[i])]/n;
            for(int s=0;s<n;s++) for(int p=0;p<18;p++)
                escape.receive(v[s][p].sum*eprob,v[s][p].best*eprob,i,s,p);
            for(int s=0;s<n;s++) table[(i+1)*n+s][17]=escape;
            for(auto ids:row.hits[i]) for(int j:*ids) {
                auto &e=edges[j];
                int k=min(l,i+int(e.word.size())), d=e.d%17;
                double weight=(1-noise)*copies[j];
                auto &prior=v[e.a];
                auto &target=table[k*n+e.b];
                for(int x=0;x<17;x++){
                    int p=(x+17-d)%17;
                    double known=weight*trans[d][p][x];
                    double start=weight*trans[d][17][x];
                    target[x].receive(known*prior[p].sum,known*prior[p].best,i,e.a,p);
                    target[x].receive(start*prior[17].sum,start*prior[17].best,i,e.a,17);
                }
            }
        }
        Cell terminal;
        for(int s=0;s<n;s++) for(int p=0;p<18;p++){
            auto &t=table[l*n+s][p];
            terminal.receive(t.sum,t.best,l,s,p);
        }
        assert(terminal.sum>0 && terminal.best>0);
        string out;
        Link b=terminal.from;
        while(b.i>0) {
            out+=b.p==17?'.':letters[key[b.p]];
            b=table[b.i*n+b.s][b.p].from;
        }
        reverse(out.begin(),out.end());
        return {log2(terminal.sum),out};
    }
};

int main(int argc,char **argv){
    if(argc!=5){cerr<<"fixed_read latin17 fold alphabet noise < graph\n";return 1;}
    Absolute m(argv[1],argv[3],stod(argv[4]));
    int fold=stoi(argv[2]);
    m.train_base(fold);
    cout<<setprecision(12);
    for(int i=0;i<int(m.data.size());i++) {
        Row &row=m.data[i];
        if(row.fold!=fold)continue;
        auto [p,y]=m.predict(row);
        cout<<i<<" "<<row.folio<<" "<<row.x.size()<<" "<<p<<" "<<y<<"\n";
    }
}
