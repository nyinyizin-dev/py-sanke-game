#!/usr/bin/env python3
import curses
import random
import time

class SnakeGame:
    def __init__(self):
        self.score = 0
        self.high_score = 0
        
    def main(self, stdscr):
        # Initialize screen
        curses.curs_set(0)  # Hide cursor
        stdscr.nodelay(1)   # Don't block on getch()
        stdscr.timeout(100) # Refresh rate
        
        # Get screen dimensions
        sh, sw = stdscr.getmaxyx()
        
        # Create a window
        w = curses.newwin(sh, sw, 0, 0)
        w.keypad(1)
        w.timeout(100)
        
        # Initialize snake
        snake_x = sw // 4
        snake_y = sh // 2
        snake = [
            [snake_y, snake_x],
            [snake_y, snake_x-1],
            [snake_y, snake_x-2]
        ]
        
        # Create food
        food = [sh//2, sw//2]
        w.addch(int(food[0]), int(food[1]), curses.ACS_PI)
        
        # Initial direction
        key = curses.KEY_RIGHT
        
        while True:
            next_key = w.getch()
            key = key if next_key == -1 else next_key
            
            # Calculate new head position
            if key == curses.KEY_DOWN:
                new_head = [snake[0][0]+1, snake[0][1]]
            elif key == curses.KEY_UP:
                new_head = [snake[0][0]-1, snake[0][1]]
            elif key == curses.KEY_LEFT:
                new_head = [snake[0][0], snake[0][1]-1]
            elif key == curses.KEY_RIGHT:
                new_head = [snake[0][0], snake[0][1]+1]
            elif key == ord('q'):
                break
            else:
                continue
                
            snake.insert(0, new_head)
            
            # Check if we hit the walls
            if (snake[0][0] in [0, sh] or 
                snake[0][1] in [0, sw] or 
                snake[0] in snake[1:]):
                return self.game_over(w)
                
            # Check if we got food
            if snake[0] == food:
                self.score += 1
                food = None
                while food is None:
                    nf = [
                        random.randint(1, sh-1),
                        random.randint(1, sw-1)
                    ]
                    food = nf if nf not in snake else None
                w.addch(food[0], food[1], curses.ACS_PI)
            else:
                # Remove tail if no food eaten
                tail = snake.pop()
                w.addch(int(tail[0]), int(tail[1]), ' ')
            
            # Draw snake
            w.addch(int(snake[0][0]), int(snake[0][1]), curses.ACS_CKBOARD)
            
            # Display score
            score_text = f"Score: {self.score}"
            w.addstr(0, 2, score_text)
            
            # Add game border
            w.border()
            
    def game_over(self, w):
        """Display game over screen"""
        sh, sw = w.getmaxyx()
        
        # Update high score
        if self.score > self.high_score:
            self.high_score = self.score
            
        # Game over messages
        game_over_msg = "GAME OVER!"
        score_msg = f"Score: {self.score}"
        high_score_msg = f"High Score: {self.high_score}"
        play_again_msg = "Press 'r' to play again or 'q' to quit"
        
        # Display messages
        w.addstr(sh//2-2, sw//2-len(game_over_msg)//2, game_over_msg)
        w.addstr(sh//2-1, sw//2-len(score_msg)//2, score_msg)
        w.addstr(sh//2, sw//2-len(high_score_msg)//2, high_score_msg)
        w.addstr(sh//2+2, sw//2-len(play_again_msg)//2, play_again_msg)
        
        w.refresh()
        
        # Wait for user input
        while True:
            key = w.getch()
            if key == ord('q'):
                return False
            elif key == ord('r'):
                self.score = 0
                return True
        
    def show_instructions(self, stdscr):
        """Show game instructions"""
        stdscr.clear()
        instructions = [
            "SNAKE GAME",
            "",
            "Instructions:",
            "- Use arrow keys to move the snake",
            "- Eat the food (◯) to grow and increase score",
            "- Don't hit the walls or yourself!",
            "- Press 'q' to quit at any time",
            "",
            "Press any key to start..."
        ]
        
        sh, sw = stdscr.getmaxyx()
        
        for i, line in enumerate(instructions):
            y = sh//2 - len(instructions)//2 + i
            x = sw//2 - len(line)//2
            if y >= 0 and y < sh:
                stdscr.addstr(y, max(0, x), line[:sw-1])
        
        stdscr.refresh()
        stdscr.getch()
    
    def run(self):
        """Main game loop"""
        try:
            while True:
                # Show instructions first
                curses.wrapper(self.show_instructions)
                
                # Run the game
                play_again = curses.wrapper(self.main)
                
                if not play_again:
                    break
                    
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    game = SnakeGame()
    game.run()
