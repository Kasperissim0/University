public class Book extends Article {
	private static final long serialVersionUID = 1L;
	private int pages;
	
	public Book(int id, String title, String publisher, int year, double price, int pages) {
		super(id, title, publisher, year, price);
		if (pages < 0) throw new IllegalArgumentException("Error: Invalid parameter."); this.pages = pages;
	}

	public int                 getPages() {
		return pages;
	}
	@Override protected double getDiscount() {
		final double yearDiscount = getAge() * 0.05, pageDiscount = (pages > 1000) ? 0.03 : 0;
		
		return (((yearDiscount > 0.3) ? 0.3 : yearDiscount) + pageDiscount);
	}
	@Override public String    toString() {		
		return super.toString() 
			   + formatLine("Pages", this.getPages());
	}
}