class Solution {
public:
    int hammingWeight(uint32_t n) {
        int time = 32;
        int count = 0;
        while(time--){
            count += n & 1;
            n = n >> 1;
        }
        return count;
    }
};
