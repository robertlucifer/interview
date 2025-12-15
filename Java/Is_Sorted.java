public class Is_Sorted{
    public static boolean sortted(int[] arr){
        for(int x =1;x<arr.length;x++){
            if (arr[x-1]>arr[x]){
                return false;
            }
            
        }
        return true;
    }
    public static void main(String[]args){
      boolean result = sortted(new int[]{1,2,3,4,5,7});  
      System.out.println("The result is "+ result);
    }
}