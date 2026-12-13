// Longest factor starting at every position. The first movement may be clipped
// and is not constrained by an unobserved preceding input.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;

using Lengths = array<int,136>;
struct Arc { int u,v,d; };
struct Label {
    string w;
    vector<Arc> arcs;
    vector<int> first;
};
struct Reader {
    vector<Label> by[128];
    Reader(istream& in) {
        int n,m;
        in>>n>>m;
        if(n!=136) throw runtime_error("expected the two-ring graph");
        map<string, Label> labels;
        for(int j=0;j<m;j++) {
            int u,v,d;
            string w;
            in>>u>>v>>d>>w;
            if(u>=0) labels[w].arcs.push_back({u,v,d});
            for(size_t i=0;i<w.size();i++) labels[w.substr(i)].first.push_back(v);
        }
        for(auto& [key, obj]:labels) {
            obj.w=key;
            auto& v=obj.first;
            sort(v.begin(),v.end());
            v.erase(unique(v.begin(),v.end()),v.end());
            by[int(key[0])].push_back(move(obj));
        }
    }
    // Return the number of symbols readable with any start. mask contains
    // permitted copies of repeated inputs as bits for 0,17,34 and 51.
    vector<int> run(const string& x,int mask) const {
        int n=x.size();
        vector<Lengths> best(n+1);
        vector<int> start(n+1);
        for(int i=n-1;i>=0;i--) {
            auto& from=best[i];
            for(auto& label:by[int(x[i])]) {
                int k=1, len=label.w.size();
                while(k<len && i+k<n && label.w[k]==x[i+k]) k++;
                const auto& to=best[k==len?i+k:n];
                for(int v:label.first) start[i]=max(start[i],k+to[v]);
                for(const auto& a:label.arcs)
                    if(a.d%17!=0 || (mask & (1<<(a.d/17))))
                        from[a.u]=max(from[a.u],k+to[a.v]);
            }
        }
        return start;
    }
};
int main(int argc,char** argv) {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    Reader reader(cin);
    int f,fold,row=0;
    string x;
    while(cin>>f>>fold>>x) {
        auto free=reader.run(x,15);
        for(int a=1;a<argc;a++) {
            int mask=stoi(argv[a]);
            auto ruled=reader.run(x,mask);
            for(int i=0;i<int(x.size());i++) {
                int k=ruled[i];
                if(k>free[i]) throw runtime_error("inconsistent path sets");
                // The proper prefix and suffix both pass, as does the full string with all copies.
                if(k<free[i] && ruled[i+1]>=k)
                    cout<<row<<" "<<mask<<" "<<i<<" "<<k+1<<" "<<x.substr(i,k+1)<<"\n";
            }
        }
        row++;
    }
}
