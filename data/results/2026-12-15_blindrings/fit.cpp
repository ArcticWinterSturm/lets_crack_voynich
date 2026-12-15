// Blind layout estimator. Stdin has sorted unit strings and training counts only.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <map>
#include <random>
#include <string>
#include <vector>
using namespace std;

using Line = array<int,68>;
struct Track {
    vector<int> order;
    int phase=0;
};
using Layout = array<Track,3>;
vector<vector<int>> cuts;
vector<string> pieces{""};
map<string,int> piece;
vector<int> join_id,seen;
vector<double> weight;
int stamp=0, width;

Line lay(const Track& t) {
    int a[204], n=0;
    for(int id:t.order)
        for(int p:cuts[id]) { assert(n<204); a[n++]=p; }
    Line result;
    for(int r=0;r<68;r++)
        result[(r+t.phase)%68]=a[(2*r+1)*n/136];
    return result;
}

double score(const array<Line,3>& rays) {
    ++stamp;
    double sum=0;
    for(int r=0;r<68;r++){
        int offset=width*rays[0][r];
        for(int k: {1,2}) {
            int id=join_id[offset+rays[k][r]];
            if(id && seen[id]!=stamp) {
                seen[id]=stamp;
                sum+=weight[id];
            }
        }
    }
    return sum;
}

int main() {
    Layout original,best;
    for(int k=0;k<3;k++){
        int m; cin>>m;
        assert((m==array<int,3>{30,18,7}[k]));
        while(m--){
            int n; cin>>n;
            vector<string> u(n);
            for(auto& v:u)cin>>v;
            original[k].order.push_back(cuts.size());
            cuts.emplace_back();
            for(int j=0;j<n;j++){
                string w;
                for(int i=k==0?0:j;i<(k==0?j+1:n);i++)w+=u[i];
                auto entry=piece.emplace(w,pieces.size());
                if(entry.second)pieces.push_back(w);
                cuts.back().push_back(entry.first->second);
            }
        }
    }
    map<string,int> ids;
    string s;
    int freq;
    weight.push_back(0);
    while(cin>>s>>freq){
        ids[s]=weight.size();
        weight.push_back(log2(1.+freq));
    }
    assert(cin.eof() && ids.size()>0);
    width=pieces.size();
    seen.resize(weight.size());
    join_id.resize(width*width);
    for(int x=1;x<width;x++)for(int y=1;y<width;y++){
        auto it=ids.find(pieces[x]+pieces[y]);
        if(it!=ids.end())join_id[x*width+y]=it->second;
    }
    mt19937 gen(53301);
    uniform_real_distribution<double> random01(0.,1.);
    double peak=-1;
    array<double,6> maxima{};
    for(int start=0;start<6;start++){
        Layout now=original;
        array<Line,3> rays;
        for(int k=0;k<3;k++){
            shuffle(now[k].order.begin(),now[k].order.end(),gen);
            now[k].phase=gen()%68;
            rays[k]=lay(now[k]);
        }
        double value=score(rays);
        for(int step=0;step<40000;step++){
            if(value>peak+1e-8){ peak=value; best=now; }
            maxima[start]=max(maxima[start],value);
            int k=gen()%3;
            auto& t=now[k];
            Track old=t;
            auto before=rays[k];
            int m=t.order.size(),i=gen()%m,j=gen()%m;
            int action=gen()%10;
            if(action==0)t.phase=(t.phase+(gen()%2?1:67))%68;
            else if(action==1)t.phase=gen()%68;
            else if(action<5)swap(t.order[i],t.order[(i+1)%m]);
            else if(action<8)swap(t.order[i],t.order[j]);
            else {
                if(i>j)swap(i,j);
                rotate(t.order.begin()+i,t.order.begin()+j,t.order.begin()+j+1);
            }
            rays[k]=lay(t);
            double candidate=score(rays);
            double temp=9.*exp(-5.3*step/40000.);
            if(candidate>=value || random01(gen)<exp((candidate-value)/temp))value=candidate;
            else { t=old; rays[k]=before; }
        }
        if(value>peak+1e-8){peak=value; best=now;}
        maxima[start]=max(maxima[start],value);
    }
    cout<<setprecision(15)<<peak;
    for(double x:maxima)cout<<" "<<x;
    cout<<"\n";
    for(auto& t:best){
        cout<<t.phase;
        for(int i:t.order)cout<<" "<<i;
        cout<<"\n";
    }
}
