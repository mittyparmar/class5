# Lab 5: Multi-Object Catcher Game

## Objective
Students will create an advanced catch-the-object game that handles multiple falling objects using Scratch, building on the concepts from previous labs.

## Materials Needed
- Computer with internet access (or Scratch installed)
- Scratch website (scratch.mit.edu)
- Access to motion, events, control, and sensing blocks

## Block Names
- Motion blocks (move steps, turn, glide, point in direction)
- Events blocks (when green flag clicked, when key pressed)
- Control blocks (repeat, wait, forever, if-then)
- Sensing blocks (touching, distance to, touch color)
- Variables blocks (create variable, set variable to, change variable by)
- List blocks (create list, add to list, delete from list)

## Exact Sequence of Blocks
1. **Start with a new project**
   - Open Scratch website
   - Click "Create" to start a new project

2. **Create the player sprite**
   - Add a sprite (use a cat or any sprite)
   - Use "when green flag clicked" event
   - Add "go to x: 0 y: -180" block to position player
   - Add "point in direction 90" block to orient player

3. **Create multiple falling objects**
   - Add multiple sprites for different objects
   - Use "when green flag clicked" event for each
   - Add "go to x: random -200 to 200 y: 180" block to position objects
   - Add "glide 2 seconds to x: y:" block to make them fall

4. **Add player movement**
   - Use "when key pressed" event
   - Add "turn 10 degrees" block to move player left/right
   - Add "move 10 steps" block to move player

5. **Add game logic**
   - Add "forever" block to create continuous game
   - Add "wait 0.1 seconds" block for timing
   - Add "create variable" block for score
   - Add "change variable by 1" block to increase score

## Screenshots Description
- **Screenshot 1**: The game interface with multiple falling objects
- **Screenshot 2**: The Code area with multiple object creation blocks
- **Screenshot 3**: The Code area with score tracking blocks

## Common Mistakes
- Not properly resetting multiple objects
- Not using variables correctly for scoring
- Not creating enough objects for a challenging game
- Not timing the game properly
- Not handling object collisions correctly

## Step-by-Step Instructions
1. Open Scratch website (scratch.mit.edu)
2. Click "Create" to start a new project
3. Add a sprite for the player (at bottom of screen)
4. Add multiple sprites for falling objects (at top of screen)
5. For the player sprite:
   - Add "when green flag clicked" event
   - Add "go to x: 0 y: -180" block
   - Add "point in direction 90" block
   - Add "when key pressed" event for left/right movement
   - Add "turn 10 degrees" blocks for movement
6. For the falling objects:
   - Add "when green flag clicked" event for each object
   - Add "go to x: random -200 to 200 y: 180" block
   - Add "glide 2 seconds to x: y:" block to make them fall
7. Create a continuous loop using "forever" blocks
8. Add a variable for scoring
9. Test the game by clicking the green flag
10. Adjust timing and difficulty as needed

## Interactive Activity
**"Multi-Object Challenge"**:
- Work in groups of 3-4 to create a multi-object game
- Each group member creates a different type of falling object
- Test the game with different difficulty levels
- Share your game with the class
- Discuss what makes a good multi-object game

## Challenge Task
Create a multi-object catch game that:
- Has at least 5 different falling objects
- Uses different colors or costumes for each object
- Has a scoring system that increases with each catch
- Includes a game over condition
- Uses variables to track score and lives
- Has different falling speeds for different objects
- Includes a restart feature

## Reflection Questions
1. How does adding more objects change the game?
2. What makes a multi-object game more challenging?
3. How can you make the game more interesting with different object types?
4. What are some creative ways to use variables in your game?