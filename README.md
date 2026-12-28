# Pixel Project

This code takes an image and models what it would look like if recreated on fabric using photochromic dyes. It also calculates how long to shine red, blue and green light to achieve the desired result for each pixel. 

## How it works
UV light first turns on all of the dyes, which makes the fabric dark. Then red, green and blue light fade the dyes until each spot reaches the desired color. It's like coloring in a whole page with colored pencils, then erasing each pixel until it's the desired color.


## What the code does
1) Takes in: an image, the fabric color, and how fast each light fades each dye.
2) Figures out: how long to shine red, green and blue light on each pixel. Each light fades more than one dye, so it solves for all three times together.
3) Saves: these files in outputs:
   - `shirt_preview.png`: what the shirt should look like after the light
   - `red_light.png`, `green_light.png`, `blue_light.png`: maps of where each light shines longest (brighter = longer)
   - `exposure_times.npy`: the exact seconds for every pixel (created when you run the code)
   - `comparison.png`: the original, the goal and the result side by side
   - `projection.gif`: the light the projector would shine, sped up
   - `shirt_fade.gif`: how the shirt would change under that light, sped up

## Results
![Original, shirt goal and result](outputs/comparison.png)

For this specific photo, 0.3% of the light times came out negative (and then set to 0 because light can't shine for a negative time), the longest exposure time was roughly 265 seconds and the average error was virtually 0(1.22e-05). 

### Animations
![Shirt changing color](outputs/shirt_projection.gif)

The shirt goes from dark to the colors of the selected image, modeling what a person would see (sped up).

![Projector light](outputs/projection.gif)

The projector shines on the whole shirt at once, but each spot needs a different amount of light. So each pixel's red, green and blue light turns off at the right moment, until everything is black.

## How to run it

```
pip install numpy pillow matplotlib
python main.py
python projector.py
python shirt_fade.py
```


## Limitations
1) Placeholder numbers: the fabric color, the dye strength and the fade speeds (`K`) are estimates, because I haven't tested real dye yet.
2) Some colors are hard to make: each light fades more than one dye, so vivid colors like strong purples can come out paler than planned.
3) Sunlight: it contains UV and visible light, so wearing the shirt outside could fade or darken the design.

## What's next
I want to try real dyes to get a better estimate for quantites like dye strength and the fade speeds. 

## Credit
Inspired by [PhotoChromeleon](https://groups.csail.mit.edu/hcie/files/research-projects/photochromeleon/2019-uist-photochromeleon-paper.pdf) (Jin et al., UIST 2019), MIT CSAIL.
