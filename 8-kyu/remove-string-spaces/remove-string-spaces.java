public class Kata {
    public static String noSpace(final String string) {
      StringBuilder sb = new StringBuilder();
      
      for(int i =0; i<string.length(); i++){
        char c = string.charAt(i);
        if ( c != ' '){
          sb.append(c);
        }
      }
      String result = sb.toString();
      
      return result;
    }
}