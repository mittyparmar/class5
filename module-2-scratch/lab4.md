# Lab 4: Catch-the-Object Game (No IF/Else)

## Objective
Students will create a simple catch-the-object game using Scratch, focusing on motion, events, and control blocks without using conditional statements.

## Materials Needed
- Computer with internet access (or Scratch installed)
- Scratch website (scratch.mit.edu)
- Access to motion, events, and control blocks

## Block Names
- Motion blocks (move steps, turn, glide, point in direction)
- Events blocks (when green flag clicked, when key pressed)
- Control blocks (repeat, wait, forever)
- Sensing blocks (touching, distance to)
- Variables blocks (create variable, set variable to, change variable by)

## Exact Sequence of Blocks
1. **Start with a new project**
   - Open Scratch website
   - Click "Create" to start a new project

2. **Create the player sprite**
   - Add a sprite (use a cat or any sprite)
   - Use "when green flag clicked" event
   - Add "go to x: 0 y: -180" block to position player
   - Add "point in direction 90" block to orient player

3. **Create the falling object**
   - Add a second sprite (use a ball or other object)
   - Use "when green flag clicked" event
   - Add "go to x: random -200 to 200 y: 180" block to position object
   - Add "glide 2 seconds to x: y:" block to make it fall

4. **Add player movement**
   - Use "when key pressed" event
   - Add "turn 10 degrees" block to move player left/right
   - Add "move 10 steps" block to move player

5. **Add game loop**
   - Add "forever" block to create continuous game
   - Add "wait 0.1 seconds" block for timing

## Screenshots Description
- **Screenshot 1**: The game interface with player and falling object
- **Screenshot 2**: The Code area with player movement blocks
- **Screenshot 3**: The Code area with falling object blocks

## Common Mistakes
- Not positioning the player correctly at the start
- Not using the correct timing for falling objects
- Forgetting to reset object position after catching
- Not using the correct event blocks for player movement
- Not creating a continuous game loop

## Step-by-Step Instructions
1. Open Scratch website (scratch.mit.edu)
2. Click "Create" to start a new project
3. Add a sprite for the player (at bottom of screen)
4. Add a sprite for the falling object (at top of screen)
5. For the player sprite:
   - Add "when green flag clicked" event
   - Add "go to x: 0 y: -180" block
   - Add "point in direction 90" block
   - Add "when key pressed" event for left/right movement
   - Add "turn 10 degrees" blocks for movement
6. For the falling object:
   - Add "when green flag clicked" event
   - Add "go to x: random -200 to 2200 y: 180" block
   - Add "glide 2 seconds to x: y:" block to make it fall
7. Create a continuous loop using "forever" blocks
8. Test the game by clicking the green flag

## Interactive Activity
**"Game Design Challenge"**:
- Work in pairs to create a catch-the-object game
- Each partner creates a different falling object
- Test each other's games
- Discuss what makes a good game
- Improve the game by adding more features

## Challenge Task
Create a catch-the-object game that:
- Has a player sprite at the bottom of the screen
- Has at least 3 different falling objects
- Uses player movement with arrow keys
- Has a continuous game loop
- Resets object position after catching
- Includes a score variable that increases when objects are caught

## Reflection Questions
1. What makes a good catch-the-object game?
2. How does timing affect the difficulty of the game?
3. What happens when you change the speed of the falling object?
4. How can you make the game more challenging?