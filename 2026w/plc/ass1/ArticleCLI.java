import java.util.ArrayList;
import java.util.List;

public class ArticleCLI {
	private static String[] args; 
	private static int currentArgument = 0;
	
	public enum Command {
		ADD   ("add"),
		LIST  ("list"),
		DELETE("delete"),
		COUNT ("count"),
		MEAN  ("meanprice"),
		OLDEST("oldest");
		
		private final String action;
		
 		Command(String action){
			this.action = action;
		}
		public String getAction() {
			return action;
		}
		static Command parse(String action) {
			for (final var value : Command.values())
				if (value.getAction().equals(action)) 
					return value;
			quit(); return null;
		}
	}
	public enum DataTypes {
		BOOK("book"),
		DVD("dvd");
		
		private final String type;
		
		DataTypes(String type){
			this.type = type;
		}
		public String getAction() {
			return type;
		}
		static DataTypes parse(String type) {
			for (final var value : DataTypes.values())
				if (value.getAction().equals(type)) 
					return value;
			quit(); return null;
		}
		
	}
	
	private static String getNextArgument() {
		if (currentArgument >= args.length) quit();
        return args[currentArgument++];
	}
	public static void    quit(final String msg) {
		System.out.println(msg);
        System.exit(1);
	}
	public static void    quit() {
		System.out.println("Error: Invalid parameter.");
        System.exit(1);
	}
	
    public static void main(String[] userInput) { ArticleCLI.args = userInput; if (args.length < 2) quit();
        final var dataManager = new ArticleManagement(new SerializedArticleDAO(getNextArgument()));
        final var action      = Command.parse(getNextArgument());
        
    	try {
    		switch (action) {
		    	case        ADD:    {
		    		Article article = switch (DataTypes.parse(getNextArgument())) {
		    	    		case BOOK -> new Book(Integer.parseInt(getNextArgument()), 
		    	    	  		   			      getNextArgument(),
		    	    	  		   			      getNextArgument(),
		    	    		                      Integer.parseInt(getNextArgument()),
		    	    	  		   			      Double.parseDouble(getNextArgument()),
		    	    	  		   			      Integer.parseInt(getNextArgument()));
		    	    	    case DVD  -> new DVD (Integer.parseInt(getNextArgument()), 
				    	  		   			      getNextArgument(),
				    	  		   			      getNextArgument(),
				    		                      Integer.parseInt(getNextArgument()),
				    	  		   			      Double.parseDouble(getNextArgument()),
				    	  		   			      Integer.parseInt(getNextArgument()),
		    	   		    					  Integer.parseInt(getNextArgument()));
		    	    	    default    -> { quit(); yield null; }
		    	    	   };
		    	    	
		    	    	   dataManager.addArticle(article);
		    	    	   System.out.println("Info: Article %d added.".formatted(article.getId()));
		    	       }
				break; case COUNT:  {
					int output = -1;
					
					if (currentArgument != args.length) {
						output = switch (DataTypes.parse(getNextArgument())) {
	    	    			case BOOK -> dataManager.countArticleAmountOfType(Book.class);
	    	    			case DVD  -> dataManager.countArticleAmountOfType(DVD.class);
	    	    			default   -> output;
	    	    	   };
					} else output = dataManager.countArticleAmountOfType();
					
					if (output != -1) System.out.println(output);
					else              quit();
				}
				break; case LIST:   {
					List<Article> output = new ArrayList<Article>(); 
					
					if (currentArgument != args.length) output.add(dataManager.getArticleWithID(Integer.parseInt(getNextArgument())));
					else                                output = dataManager.getAllArticles();
					
					for (final var entry : output)
						System.out.println(entry);
				}
				break; case DELETE: {
					final var id = Integer.parseInt(getNextArgument());
					
					dataManager.removeArticle(id);
					System.out.println("Info: Article %d deleted.".formatted(id));
				}
				break; case OLDEST: {
					for (final var id : dataManager.getOldestArticleIDs())
						System.out.println("Id: " + id);
				}
				break; case MEAN:   {
					System.out.println(Article.getDecimalFormat().format(dataManager.getMeanPriceOfAllArticles()));
				}
				break; default: System.exit(1);
	    	}
    	} catch (NumberFormatException e)    { quit(); }
    	  catch (IllegalArgumentException e) { quit(e.getMessage()); } // print the actual error
    	  catch (Error e) { quit(); }
    	
    	System.exit(0);
    }

}
