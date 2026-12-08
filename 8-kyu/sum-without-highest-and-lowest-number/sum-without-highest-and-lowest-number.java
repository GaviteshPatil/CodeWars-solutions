public class Kata
{
  public static int sum(int[] numbers)
  {
    if (numbers == null || numbers.length <=2 ){
      return 0;
    }
    int total = 0;
    int low = numbers[0];
    int high = numbers[0];
    for(int num : numbers){
      total+=num ;
      if(num < low){
        low=num;
      }
      if(num > high){
        high= num ;
      }
    }
    return total - ( high +low );
  }
}