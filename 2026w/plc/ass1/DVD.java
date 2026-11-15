public class DVD extends Article {
	private static final long serialVersionUID = 1L;
	private int length; private AgeRating rating;
	
	public DVD(int id, String title, String publisher, int year, double price, int length, int ageRating) {
		super(id, title, publisher, year, price);
		if (length < 0)    throw new IllegalArgumentException("Error: Invalid parameter."); this.length = length;
		this.rating = AgeRating.parse(ageRating);
	}
	
	public enum AgeRating {
		AGE_0 (0 , 0.20),
		AGE_6 (6 , 0.15),
		AGE_12(12, 0.10),
		AGE_16(16, 0.05),
		AGE_18(18, 0.00);
		
		private final int age; private final double discount;
		
		AgeRating(int age, double discount){
			this.age = age; this.discount = discount;
		}
		
		public int getAge() {
			return age;
		}
		public double getDiscount() {
			return discount;
		}
		static AgeRating parse(int age) {
			for (final var value : AgeRating.values())
				if (value.getAge() == age)
					return value;
			ArticleCLI.quit("Error: Invalid age rating."); return null;
		}
		
	}
	
	public int              getLength() {
		return length;
	}

	public AgeRating        getRating() {
		return rating;
	}
	@Override public double getDiscount() {
		return rating.getDiscount();
	}
	@Override public String toString() {
		return super.toString()
			   + formatLine("Length", this.getLength())
			   + formatLine("Age rating", this.getRating().getAge());
	}
}