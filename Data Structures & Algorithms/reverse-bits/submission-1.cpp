class Solution {
public:
    uint32_t reverseBits(uint32_t n) {
        uint32_t res = 0;
        int round = 32;
        while(round--){
            res <<= 1;
            res |= (n & 1);
            n >>= 1;
        }
        return res;
    }
};
