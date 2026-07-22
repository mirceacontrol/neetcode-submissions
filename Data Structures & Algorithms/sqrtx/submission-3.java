class Solution {
    public int mySqrt(int x) {
        int l = 0;
        int r = x / 2;
        int m = 0;
        while(l <= r){
            System.out.print("left=" + l + " ");
            System.out.print("right=" + r + " ");
            m = (l + r)/2;
            long power1 = (long)m*m;
            long power2 = (long)(m+1)*(m+1);
            System.out.println("middle=" + m + "");
            System.out.println("m*m="+ power1);
            if(power1 <= x && power2 > x){
                return m;
            }
            else if((long)m * m > x){
                System.out.println("scade");
                r = m - 1;
            }
            else if((long)m * m < x){
                l = m + 1;
                System.out.println("creste");
            }
        }
        return x;
    }
}