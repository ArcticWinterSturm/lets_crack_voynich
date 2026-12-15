// Use the exact same wheel and complete-stretch recognizer as I504.
#define main unused_i504
#include "../2026-12-14_intersection/grid.cpp"
#undef main

struct Edge { int s,t,d; };
vector<vector<Edge>> rows;
struct Probe {
    Run run;
    struct At { int i,j,u; };
    vector<At> spans;
    Probe(const string& x,int center):run(x,false) {
        for(auto& [w,u]:dict.ids[0]) {
            for(int j=0;j<int(w.size());j++) if(w[j]==x[center]){
                int start=center-j,stop=start+w.size();
                int i=max(0,start),k=min(int(x.size()),stop);
                if(x.compare(i,k-i,w,i-start,k-i)==0) spans.push_back({i,k,u});
            }
        }
    }
    int evaluate() const {
        int n=run.n;
        vector<Mask> f(n+1),b(n+1);
        f[0]=b[n]=all;
        for(int i=0;i<n;i++) if(f[i].any()){
            auto p=run.pos[i];
            for(int h=p.start;h<p.stop;h++){
                auto [j,u]=run.spans[h];
                if(j<n) f[j].add(i?dict.rel[u].apply(f[i]):dict.begin[u]);
            }
        }
        for(int i=n-1;i>0;i--){
            auto p=run.pos[i];
            for(int h=p.start;h<p.stop;h++){
                auto [j,u]=run.spans[h];
                if(b[j].any()) b[i].add(j==n?dict.end[u]:dict.rel[u].apply(b[j],true));
            }
        }
        int result=0;
        for(auto [i,j,u]:spans)
            for(auto [s,t,d]:rows[u])
                if((f[i].bits[s/64]>>(s%64)&1) && (b[j].bits[t/64]>>(t%64)&1))
                    result |= 1<<(d%17);
        return result;
    }
};

int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    assert(argc==3);
    prepare();
    int n,m; cin>>n>>m;
    vector<Run> runs;
    for(int i=0;i<8*n;i++){string x; cin>>x; runs.emplace_back(x,false);}
    vector<Probe> probes;
    for(int i=0;i<m;i++){string x; int k; cin>>x>>k; probes.emplace_back(x,k);}
    rows.resize(dict.rel.size());
    vector<Mask> f,b;
    for(int z=stoi(argv[1]);z<stoi(argv[2]);z++){
        int a=z/68,offset=z%68;
        wheel(a,offset);
        for(auto& row:rows) row.clear();
        for(int s=0;s<136;s++) for(int d=0;d<68;d++){
            int g=s/2,last=s%2,pos=(d+last*g)%68;
            int head=(d+68-(last?offset:a))%68;
            for(int k=0;k<2;k++){
                int u=emission[last][head][k][(pos+68-k*g)%68];
                if(u>=0) rows[u].push_back({s,2*(k?pos:(g+68-pos)%68)+k,d});
            }
        }
        cout<<a<<'\t'<<offset;
        for(int j=0;j<8;j++){
            int count=0;
            for(int i=j*n;i<(j+1)*n;i++) count+=(runs[i].test(false,f,b)=='2');
            cout<<'\t'<<count;
        }
        for(auto& p:probes) cout<<'\t'<<p.evaluate();
        cout<<'\n';
    }
}
