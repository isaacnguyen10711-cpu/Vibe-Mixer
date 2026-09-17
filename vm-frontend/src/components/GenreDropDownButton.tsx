
type GenreDropDownButtonProps = {
    value: string;
    onChange: (genre: string) => void;
};

function GenreDropDownButton(props: GenreDropDownButtonProps) {
    return (
        <div className="flex items-center gap-2">
            <select
                value={props.value}
                onChange={(event) => props.onChange(event.target.value)}
                className="rounded-lg border border-violet-300 bg-white px-2 py-2 text-sm font-semibold text-violet-900 transition hover:cursor-pointer hover:border-violet-500 focus:outline-2 focus:outline-violet-500 md:text-base"
            >
                <option value="any" className="font-medium">Genre</option>
                <option value="pop" className="font-medium">Pop</option>
                <option value="rnb" className="font-medium">R&B</option>
                <option value="hiphop" className="font-medium">Hip-Hop</option>
                <option value="indie" className="font-medium">Indie</option>
                <option value="jazz" className="font-medium">Jazz</option>
            </select>
        </div>
    )
}

export default GenreDropDownButton
