class Solution {
    public int mySqrt(int x) {
        int l = 0;
        int r = x / 2;
        int m = 0;
        while(l <= r){
            m = (l + r)/2;
            if((long)m*m <= x && (long)(m+1)*(m+1) > x){
                return m;
            }
            else if((long)m * m > x){
                r = m - 1;
            }
            else if((long)m * m < x){
                l = m + 1;
            }
        }
        return x;
    }
}