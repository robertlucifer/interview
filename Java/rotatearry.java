public class rotatearry {
    static int[] rotatearry1(int[] a,int k){
        int[] result = new int[a.length];
        int rotation = k%a.length;
        int index = 0;
        for(int i = rotation;i<result.length;i++){
            result[index]=a[i];
            index+=1;
        }
        for (int j=0;j<rotation;j++){
            
            result[index]=a[j];
            index+=1;
        }
        return result;
    }
    public static void main(String[]args){
        int[] result = rotatearry1(new int[] {1,2,3,4,5,6,7,8}, 5);
        for (int value:result){
            System.out.print(value+ " ");
        }
    }

}
