import java.text.DecimalFormat;
import java.text.DecimalFormatSymbols;

public abstract class Article implements java.io.Serializable {
	private static final long serialVersionUID = 1L;
	private int id; private int year; private double price;
	private String title; private String publisher;
	
	public Article(int id, String title, String publisher, int year, double price) {
		super();
		this.setId(id); this.setYear(year);
		this.setPrice(price); this.setTitle(title);
		this.setPublisher(publisher);
	}
	
	// access
	public int    getId() {
		return id;
	}
	public int    setId(int id) {
		if (id < 0) throw new IllegalArgumentException("Error: Invalid parameter."); 
		return this.id = id; 
	}
	public int    getYear() {
		return year;
	}
	public int    setYear(int year) {
		if (year < 0 || year > java.time.Year.now().getValue()) throw new IllegalArgumentException("Error: Invalid release year."); 
		return this.year = year;
	}
	public double getPurePrice() {
		return price;
	}
	public double setPrice(double price) {
		if (price < 0) throw new IllegalArgumentException("Error: Invalid parameter."); 
		return this.price = price; 
	}
	public String getTitle() {
		return title;
	}
	public String setTitle(String title) {
		if (title.isBlank()) throw new IllegalArgumentException("Error: Invalid parameter."); 
		return this.title = title;
	}
	public String getPublisher() {
		return publisher;
	}
	public String setPublisher(String publisher) {
		if (publisher.isBlank()) throw new IllegalArgumentException("Error: Invalid parameter."); 
		return this.publisher = publisher;
	}

	// functionality
	public static DecimalFormat getDecimalFormat() {
		DecimalFormatSymbols dfs = DecimalFormatSymbols.getInstance();
		dfs.setDecimalSeparator('.');
		return new DecimalFormat("0.00", dfs);
	}
	protected final String      formatLine(String label, Object value) {
		return "%-12s%s%n".formatted(label + ":", value);
	}
	public int                  getAge() {
		return java.time.Year.now().getValue() - year;
	}
	public double               getPrice() {
		return price * (1 - getDiscount());
	}
	@Override public String     toString() {
		final var formatter = Article.getDecimalFormat();
		
		return formatLine("Type", this.getClass().getSimpleName())
			   + formatLine("Id", this.getId())
			   + formatLine("Title", this.getTitle())
			   + formatLine("Year", this.getYear())
			   + formatLine("Publisher", this.getPublisher())
			   + formatLine("Base price", formatter.format(this.getPurePrice()))
			   + formatLine("Price", formatter.format(this.getPrice()));
	}
	protected abstract double   getDiscount();
}