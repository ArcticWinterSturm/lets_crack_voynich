// For each b, recognize every four-character substring. Encode by base 26.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;

using Bits = array<uint64_t,3>;
void add(Bits &a,const Bits& b){ for(int i=0;i<3;i++) a[i]|=b[i]; }
void put(Bits &a,int i){ a[i/64]|=1ULL<<(i%64); }
bool hit(const Bits &a,const Bits& b){return (a[0]&b[0])|(a[1]&b[1])|(a[2]&b[2]);}
constexpr int A=26,B=A*A,C=A*B,N=A*C;
int code(const string &x,int i,int n) {
    int z=0;
    for(int j=i;j<i+n;j++){
        assert(x[j]>='a'&&x[j]<='z');
        z=z*A+(x[j]-'a');
    }
    return z;
}
struct Moves {
    vector<Bits> left[4],right[4];
    vector<array<Bits,136>> step[3];
    vector<char> inside;
    Moves():inside(N,0){
        int count=1;
        for(int i=1;i<=3;i++){
            count*=A;
            left[i].resize(count);right[i].resize(count);
            if(i<3)step[i].resize(count);
        }
    }
    void edge(int s,int t,const string& w){
        int n=w.size();
        if(n==0||w.find('@')!=string::npos) return;
        for(int l=1;l<=3&&l<=n;l++){
            put(left[l][code(w,n-l,l)],t);
            put(right[l][code(w,0,l)],s);
        }
        if(n<=2) put(step[n][code(w,0,n)][s],t);
        for(int j=0;j+4<=n;j++) inside[code(w,j,4)]=1;
    }
    void finish(){
        // All left fragments ending at a boundary. A prefix of length
        // at most three can add at most two complete characters.
        for(int n=2;n<=3;n++){
            for(int x=0;x<int(left[n].size());x++){
                for(int l=1;l<n;l++){
                    int base=l==1?A:B;
                    const Bits &a=left[n-l][x/base];
                    auto& row=step[l][x%base];
                    for(int i=0;i<3;i++)
                        for(auto v=a[i];v;v&=v-1)
                            add(left[n][x],row[64*i+__builtin_ctzll(v)]);
                }
            }
        }
        for(int x=0;x<N;x++)
            if(hit(left[1][x/C],right[3][x%C])||hit(left[2][x/B],right[2][x%B])
               ||hit(left[3][x/A],right[1][x%A])) inside[x]=1;
        cout.write(inside.data(),N);
    }
};
int main(){
    ios::sync_with_stdio(false);
    string head[68],inner[2][68][2];
    auto item=[](){string w; cin>>w; assert(cin);return w=="-"?"":w;};
    for(auto& h:head) h=item();
    for(auto& row:inner)for(auto& cell:row)for(auto& w:cell)w=item();
    set<string> heads(head,head+68);
    Moves freeFirst;
    for(int g=0;g<68;g++)for(int d=0;d<68;d++)for(int k=0;k<2;k++){
        int j=(d+68-k*g)%68;
        int t=2*(k?d:(g+68-d)%68)+k;
        for(auto& h:heads){
            string w=h+inner[k][j][!h.empty()];
            if(k&&j==11&&!h.empty()) w+="e";
            freeFirst.edge(2*g,t,w);
        }
    }
    for(int b=0;b<68;b++){
        Moves z=freeFirst;
        for(int g=0;g<68;g++)for(int d=0;d<68;d++)for(int k=0;k<2;k++){
            int p=(d+g)%68;
            int j=(p+68-k*g)%68;
            int t=2*(k?p:(g+68-p)%68)+k;
            const auto& h=head[(d+68-b)%68];
            z.edge(2*g+1,t,h+inner[k][j][!h.empty()]);
        }
        z.finish();
    }
}
