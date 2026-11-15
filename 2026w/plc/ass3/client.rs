use std::fs;
use std::io::Write;
use crate::complex::Complex;
use crate::fractal::Fractal;
use crate::image::Image;

// implement the parse_args() function here

pub fn save_ppm_p6(image: &Image, filename: &str) -> std::io::Result<()> {
    // your implementation here
    Ok(())
}


// do not change code below
pub fn save_ppm(image: &Image, filename: &str, format: &str) -> std::io::Result<()> {
    if format == "P3" {
        save_ppm_p3(image, filename)
    } else if format == "P6" {
        save_ppm_p6(image, filename)
    } else {
        Err(std::io::Error::new(std::io::ErrorKind::InvalidInput, "Unsupported PPM format"))
    }
}

pub fn save_ppm_p3(image: &Image, filename: &str) -> std::io::Result<()> {
let mut s = String::new();
    s.push_str(&format!("P3\n{} {}\n255\n", image.width, image.height));
    
    for y in 0..image.height {
        for x in 0..image.width {
            let pixel = image.get(x, y).unwrap();
            s.push_str(&format!("{}\n", pixel));
        }
    }

    fs::write(filename, s)?;

    Ok(())
}
