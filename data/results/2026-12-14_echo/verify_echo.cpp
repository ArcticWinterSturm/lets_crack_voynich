#define LEAF_LIBRARY
#include "leaf_joint.cpp"

// Check the Python candidate paths by tracking the origin of ring 3 and
// reading actual spokes. A final "-" leaves the next letter unconstrained.
int main() {
    prepare();
    int h,g,n;
    Test trial;
    while(cin>>h>>g>>n){
        trial.shift[0]=h;
        trial.shift[1]=g;
        trial.states.clear();
        for(int gap=0;gap<68;gap++){
            trial.states.push_back(gap*68+h);
            trial.states.push_back(gap*68+(gap+g)%68);
        }
        Test::Pattern terms;
        while(n--){
            string w,code;
            cin>>w>>code;
            Input key;
            if(code!="-")for(char c:code)key.push_back(c-'A');
            terms.emplace_back(w,key);
        }
        cout<<trial.fits(terms)<<'\n';
    }
}
