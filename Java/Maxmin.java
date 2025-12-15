public class Maxmin {
    public static int[] sample(int[] x){
        int maxvalue = x[0];
        int minvalue = x[0];
        for (int result:x){
            if (maxvalue<result){
                maxvalue=result;
            }
            if (minvalue>result){
                minvalue=result;
            }
        }
        return new int[]{maxvalue,minvalue};
    }
 public static void main(String[]args){
    int[] result = sample(new int[]{3, 5, 4, 1, 9});
    System.out.println("Max value " + result[0]);
    System.out.println("Min value " + result[1]);
 }   
}
