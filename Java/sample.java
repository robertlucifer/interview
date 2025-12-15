public class sample{
    public static int[] sortarrry(int[] y){
        int left = 0;
        for(int a = 0;a<y.length;a++){
            if (y[a]!=0) {
                int temp = y[left];
                y[left] = y[a];
                y[a] = temp;
                left+=1;
            }
        }

        return y;
    }

    public static void main(String[]args){
        int[] result = sortarrry(new int[]{0,1,0,3,12});
        for (int value:result){
            System.out.print(value+ " ");
        }

    }
}