class Solution {
public:
    bool isValid(string s) {
        unordered_map<char,char> m;
        m.insert({')', '('});
        m.insert({']', '['});
        m.insert({'}', '{'});
        stack<char> st;
        for (char &c : s){
            if (m.contains(c)){
                if (st.empty() || m[c] != st.top()) return false;
                else st.pop();
            }else{
                st.push(c);
            }
        }
        return st.empty();
    }
};
